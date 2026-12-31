"""Daily prices job.

Purpose: after each trading session, fetch daily OHLCV for the active
watchlist for every session since the last one stored (normally just today),
so a day missed because the source failed is filled by the next run. Writes
bronze, then silver `prices_daily`. A suspended ticker produces no row
instead of an error.

Plan: T1, week 2 (gap filling checked in week 4).
"""
