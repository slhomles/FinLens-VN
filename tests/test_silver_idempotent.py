"""Silver idempotency, backfill and gap-filling tests.

Purpose: check that running ingestion twice for the same day leaves the
silver tables unchanged (same checksum); that a backfill interrupted midway
and run again produces the same tables as one uninterrupted run; and that a
session missed because the source failed is filled by the next run.

Plan: T1, week 2 (gap filling in week 4).
"""
