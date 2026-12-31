"""Bronze layer.

Purpose: store every raw payload exactly as received, append-only, with its
source, request parameters, fetched_at (UTC) and a sha256 hash, so any silver
table can be rebuilt and audited later.

Plan: T1, week 2.
"""
