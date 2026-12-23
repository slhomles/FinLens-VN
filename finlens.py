"""FinLens VN. Công cụ số liệu chạy offline, nhận tham số đã chuẩn hóa."""

import argparse
from datetime import date
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = json.loads((BASE / "facts.json").read_text(encoding="utf-8"))
CASES = json.loads((BASE / "cases.json").read_text(encoding="utf-8"))


def query(ticker, action, metric, year, months, as_of):
    """Trả dữ liệu có nguồn. as_of là ngày cuối cùng được phép xem."""
    if metric not in ("revenue", "pbt") or action not in ("amount", "q3", "yoy", "reconcile"):
        raise ValueError("Thao tác hoặc chỉ tiêu chưa được hỗ trợ.")
    if months not in (6, 9) or (action == "q3" and months != 9):
        raise ValueError("Cần kỳ 6 hoặc 9 tháng. Tách quý III dùng kỳ 9 tháng.")
    cutoff = date.fromisoformat(as_of)
    visible = [d for d in DATA if d["ticker"] == ticker and
               date.fromisoformat(d["published_at"]) <= cutoff]

    def lookup(y, m):
        return max((d for d in visible if d["year"] == y and d["months"] == m),
                   key=lambda d: d["published_at"], default=None)

    missing = {"status": "insufficient_evidence", "value": None, "sources": [],
               "message": "Tập nguồn hiện có chưa đủ bằng chứng tại ngày được hỏi."}
    doc = lookup(year, months)
    if doc is None:
        return missing
    used = [doc]
    x = doc[metric]["amount"]
    result = {"status": "ok", "metric": metric, "as_of": as_of, "unit": doc["unit"],
              "value": x, "method": "Số lũy kế trong công bố của doanh nghiệp."}
    if action == "q3":
        half = lookup(year, 6)
        if half is None or half["unit"] != doc["unit"]:
            return missing
        used.append(half)
        y = half[metric]["amount"]
        result.update(value=x - y, method=f"Ước tính quý III từ lũy kế 9 tháng trừ 6 tháng ({x} − {y}).")
    if action in ("yoy", "reconcile"):
        result.update(unit="%", value=doc[metric]["issuer_yoy_pct"],
                      method="Tốc độ tăng trưởng cùng kỳ do FPT công bố.")
        if doc.get("comparison_note"):
            result["warning"] = doc["comparison_note"]
        if action == "reconcile":
            prior = lookup(year - 1, months)
            if prior is None or not doc.get("comparison_note") or prior["unit"] != doc["unit"]:
                return missing
            y = prior[metric]["amount"]
            if not y:
                return missing
            used.append(prior)
            result["raw_change_pct"] = round(100 * (x / y - 1), 2)
            result["diagnostic"] = (f"({x} / {y} − 1) × 100 dùng hai số gốc khác cơ sở. "
                                    "Chỉ hiển thị để giải thích chênh lệch.")
    result["sources"] = [{key: d[key] for key in ("id", "published_at", "url", "section")} for d in used]
    if "warning" in result:
        result["sources"][0]["note_section"] = doc["note_section"]
    return result


def test():
    for case in CASES:
        args = case["arguments"]
        result = query(**args)
        expected = case["expected"]
        for key, value in expected.items():
            actual = bool(result.get("warning")) if key == "must_warn" else result[key]
            if actual != value:
                raise AssertionError((case["id"], key, actual, value))
        if result["status"] == "ok":
            required = 2 if args["action"] in ("reconcile", "q3") else 1
            if len(result["sources"]) != required:
                raise AssertionError(f"Thiếu nguồn ở ca {case['id']}")
        if any(d["published_at"] > args["as_of"] for d in result["sources"]):
            raise AssertionError(f"Dùng dữ liệu tương lai ở ca {case['id']}")
    print(f"PASS {len(CASES)}/{len(CASES)} ca kiểm thử công cụ số liệu.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--test", action="store_true")
    parser.add_argument("--case", type=int, default=9, choices=range(1, len(CASES)+1))
    args = parser.parse_args()
    if args.test:
        test()
    else:
        sample = CASES[args.case - 1]
        print(sample["question"])
        print(json.dumps(query(**sample["arguments"]), indent=2, ensure_ascii=False))
