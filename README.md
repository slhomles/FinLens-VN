# FinLens VN • Trợ lý đọc báo cáo cổ phiếu Việt Nam

Một nhà đầu tư theo dõi FPT muốn biết điều gì đã thay đổi kể từ kỳ trước, nguyên nhân nào được doanh nghiệp giải thích và số liệu nào cần thận trọng khi so sánh. Mỗi trả lời cần nêu kỳ, đơn vị, căn cứ và đường dẫn đến tài liệu gốc. Phạm vi ban đầu là đọc báo cáo kinh doanh, không đưa khuyến nghị mua bán.

## Chạy thử trong 2 phút

Giải nén, mở terminal trong thư mục chứa `finlens.py`. Dùng Python 3.10 trở lên. Không cần cài thư viện, tạo tài khoản AWS hay nhập API key.

```sh
python finlens.py
python finlens.py --case 4
python finlens.py --case 11
python finlens.py --test
```

Trên Windows có thể thay `python` bằng `py`, trên Linux có thể dùng `python3`. Nếu terminal gặp lỗi hiển thị tiếng Việt, chạy `python -X utf8 finlens.py`.

- Ca 9 mặc định giải thích vì sao mức thay đổi của hai doanh thu gốc là −19,77% trong khi FPT công bố tăng 12,4% trên cùng cơ sở.
- Ca 4 ước tính doanh thu riêng quý III/2026 từ số đã làm tròn trong hai thông cáo. 40.023 trừ 26.269 bằng 13.754 tỷ đồng.
- Ca 11 kiểm tra tại ngày 30/09/2026. Thông cáo 9 tháng được đăng ngày 21/10/2026 nên công cụ báo chưa có bằng chứng trong tập dữ liệu.
- Cờ `--test` kiểm tra 12 đầu vào có cấu trúc, số liệu, cảnh báo, số lượng nguồn và giới hạn thời điểm. Kết quả không đo năng lực đọc hiểu câu hỏi của AI.

## Trong gói này

| Tệp | Nội dung |
|---|---|
| `facts.json` | Bốn công bố FPT được nhập và kiểm tra thủ công. Mỗi bản ghi có ngày đăng, kỳ, nguồn, hai chỉ tiêu và mức tăng trưởng do FPT công bố. |
| `finlens.py` | Công cụ chỉ đọc. Hàm `query` nhận các tham số có cấu trúc và trả kết quả dưới dạng dictionary. |
| `cases.json` | 12 câu hỏi tiếng Việt đi kèm bộ tham số mẫu và đáp án để phát triển agent. |

Đây là phần tính toán tham chiếu chạy offline. CLI đang dùng sẵn tham số theo mã ca. Bước tiếp theo là cho mô hình tự tạo tham số từ câu hỏi. Gói này chưa có LLM, RAG, giao diện, Airflow hay hạ tầng AWS. Chỉ tiêu `pbt` là lợi nhuận trước thuế. Các khoản tiền tính bằng tỷ đồng, mức tăng trưởng lưu theo đơn vị phần trăm, ví dụ 12.4 nghĩa là 12,4%.

## Bài toán dữ liệu quan trọng nhất

Giữ hai mốc riêng biệt là thời gian mà báo cáo phản ánh và thời điểm nhà đầu tư có thể đọc được báo cáo. Với bản sửa đổi, lưu cả bản cũ. Khi hỏi về quá khứ, chỉ truy xuất các phiên bản đã công bố đến ngày hỏi. Với môi trường thật, dùng cả giờ và múi giờ.

Tách biệt số công bố gốc, số kỳ trước đã điều chỉnh và số tự tính. Trường hợp FPT dùng tỷ lệ công bố trong thông cáo 2026, không suy ra mẫu số chính xác từ một tỷ lệ đã làm tròn. Trong bộ mẫu, chú thích thay đổi phương pháp chỉ gắn với tài liệu 9 tháng 2026 đã kiểm tra. Tác vụ đối chiếu từ chối nếu thiếu chú thích. Khi mở rộng, chỉ lấy hiệu số lũy kế cho chỉ tiêu cộng dồn có cùng cơ sở, phạm vi và đơn vị. Không áp dụng cho số dư, EPS hoặc tỷ lệ.

## Lộ trình đề xuất cho một người làm ngoài giờ

| Tuần | Việc chính | Cách nghiệm thu |
|---|---|---|
| 1 | Cho mô hình chuyển câu hỏi thành tham số của `query`. Dùng Pydantic kiểm tra kiểu và giá trị cho phép. | Chỉ gửi câu hỏi cho mô hình. So tham số được tạo với `arguments` sau khi nhận kết quả. |
| 2 | Dùng LangGraph điều phối tra số, tra chú thích, đối chiếu, xác minh và trả lời. | Với câu hỏi mơ hồ về kỳ, yêu cầu làm rõ. Thiếu chứng cứ thì dừng. Giới hạn số lượt gọi. |
| 3 | Nạp nguồn từ danh sách URL bằng Airflow, lưu bản gốc theo phiên bản trong MinIO. Đưa số liệu đã xác nhận vào PostgreSQL. | Nạp lại cùng tệp không tăng số bản ghi. Bản đính chính tạo phiên bản mới. |
| 4 | Lưu đoạn văn và embedding trong pgvector. Lọc theo doanh nghiệp, thời gian công bố và kỳ trước khi tìm kiếm. Tạo API FastAPI. | Câu hỏi giải thích phải trỏ đến đoạn có bằng chứng. Số liệu lấy qua công cụ. |
| 5 | Làm trang hỏi đáp và bản tin khi có báo cáo mới. Thêm một doanh nghiệp bán lẻ như MWG cùng bộ câu hỏi giữ riêng. | Người đọc mở được nguồn từ từng kết luận. So sánh với bản RAG chỉ tìm văn bản. |
| 6 | Tách luồng phân phối bản tin lên AWS. Dùng Terraform và ghi lại cách thu hồi tài nguyên. | Thử gửi trùng, gửi lỗi, kiểm tra quyền truy cập và báo cáo chi phí mỗi bản tin. |

## Thiết kế agent

1. Chọn thao tác `amount` (giá trị lũy kế), `q3` (ước tính quý III), `yoy` (tăng trưởng do doanh nghiệp công bố) hoặc `reconcile` (đối chiếu chênh lệch). Kiểm tra ticker, chỉ tiêu, năm, kỳ báo cáo và ngày giới hạn.
2. Gọi `query`. Nếu cần nguyên nhân, tìm thêm chú thích gốc qua công cụ tìm tài liệu. Chỉ dùng dữ liệu có trong phạm vi nguồn cho phép.
3. Nếu khác cơ sở, hiển thị cảnh báo bên cạnh phép tính. Nếu không tìm được lý do, ghi rõ chưa xác định được. Không cho mô hình suy đoán động cơ.
4. Kiểm tra số, đơn vị, ngày nguồn và liên kết bằng mã. Tạo câu trả lời với các phần kết quả, căn cứ, điều cần lưu ý và nguồn.
5. Ghi lại từng lần gọi công cụ, thời gian, token, lỗi và phiên bản mô hình để đánh giá.

## Lab AWS và mục tiêu SAA

Chỉ đồng bộ bản tin đã kiểm tra lên S3 riêng tư. Tránh mở cổng vào máy cá nhân. Dùng thông báo từ S3 cho hàng đợi SQS Standard cùng Region. Lambda đọc sự kiện và ghi chỉ mục vào DynamoDB theo khóa gồm mã, kỳ và phiên bản. Dùng ghi có điều kiện, coi sự kiện trùng đã xử lý là thành công. Chuyển bản tin lỗi nhiều lần sang hàng đợi lỗi. Truy vấn chỉ mục qua API có xác thực khi cần.

| Mảng ôn tập | Bài thực hành |
|---|---|
| Bảo mật | Chặn S3 public, tách quyền ghi nguồn và quyền đọc của Lambda. Thử truy cập ngoài phạm vi được cấp. |
| Chịu lỗi | Phát lại sự kiện trùng và mô phỏng Lambda lỗi. Khôi phục bằng cách xử lý lại hàng đợi lỗi. |
| Hiệu năng | Đo p95 khi thay đổi số bản ghi mỗi lần xử lý. So sánh theo cùng lượng dữ liệu. |
| Chi phí | Bật cảnh báo AWS Budgets, giới hạn số lần gọi mô hình trong ứng dụng và xóa lab khi xong. Cảnh báo ngân sách có thể đến trễ. |

## Đo lường để đưa lên CV

Giữ 12 ca để phát triển. Tạo tập đánh giá riêng với kỳ hoặc doanh nghiệp chưa dùng khi chỉnh prompt. So sánh hai phương án cùng mô hình và nguồn dữ liệu. Phương án A chỉ dùng RAG văn bản. Phương án B có thêm công cụ số liệu và kiểm tra nguồn.

- Tỷ lệ câu trả lời đúng đủ giá trị, đơn vị, kỳ và cơ sở tính.
- Tỷ lệ trích dẫn có đoạn nguồn thực sự hỗ trợ kết luận, do người đọc kiểm tra.
- Tỷ lệ từ chối đúng khi thiếu dữ liệu và số lần dùng nguồn công bố sau ngày hỏi.
- Độ trễ p95 và chi phí trung bình trên một câu hỏi. Ghi cả số câu và điều kiện đo.

## Nguồn

- [FPT • 6 tháng 2025 • 2025-07-17](https://fpt.com/vi/tin-tuc/loi-nhuan-truoc-thue-6-thang-cua-fpt-tang-18-5-phan-tram)
- [FPT • 9 tháng 2025 • 2025-10-19](https://fpt.com/vi/tin-tuc/ket-qua-kinh-doanh-9-thang-dau-nam-2025)
- [FPT • 6 tháng 2026 • 2026-07-16](https://fpt.com/vi/tin-tuc/6-thang-dau-nam-2026-loi-nhuan-truoc-thue-cua-fpt-tang-truong-18-1)
- [FPT • 9 tháng 2026 • 2026-10-21](https://fpt.com/vi/tin-tuc/9-thang-doanh-thu-va-loi-nhuan-truoc-thue-cua-fpt-tang-12-4-va-17-0)
- [Báo cáo quan hệ cổ đông MWG](https://mwg.vn/bao-cao)
- [Đề cương AWS Solutions Architect Associate](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/solutions-architect-associate-03.html)
- [Thông báo sự kiện S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/notification-how-to-event-types-and-destinations.html)
- [Lambda với SQS](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html)
- [DynamoDB PutItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_PutItem.html)
- [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-best-practices.html)
