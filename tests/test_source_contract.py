"""Source adapter contract tests.

Purpose: check that every adapter returns rows with the fields required by
`prices_daily` and `market_daily`, returns an empty result (not an error) for
a suspended ticker, and retries when the source reports a rate limit.

Plan: T1, week 2.
"""
