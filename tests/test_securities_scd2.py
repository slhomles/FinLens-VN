"""Securities master SCD2 tests.

Purpose: with a synthetic ticker moved from HNX to HOSE, check that a lookup
as of 23/12/2026 returns HNX with a 10% price band and a lookup as of
28/12/2026 returns HOSE with a 7% band, and that running the job again with
unchanged data adds no new version.

Plan: T1, week 2.
"""
