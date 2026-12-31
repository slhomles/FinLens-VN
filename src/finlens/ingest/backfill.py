"""Historical backfill.

Purpose: load history for every watchlist ticker as far back as the source
allows (target: 10 years), in resumable chunks that respect rate limits.
Re-running after an interruption continues where it stopped and yields the
same tables.

Plan: T1, week 2 (reused by the `onboard` command in T5).
"""
