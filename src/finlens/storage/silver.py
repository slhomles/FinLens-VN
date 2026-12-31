"""Silver layer.

Purpose: turn bronze payloads into the typed Parquet tables defined in
docs/data-contracts.md, using idempotent upserts on each table's natural key,
so re-running a day or a backfill never creates duplicates or changes results.

Plan: T1, week 2.
"""
