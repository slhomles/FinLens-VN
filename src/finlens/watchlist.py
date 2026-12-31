"""Watchlist.

Purpose: load watchlist.yaml from the private repository, validate each entry
(ticker, statement template family, start date, status) and keep its history,
so any date can answer "which tickers were tracked then". Entries outside the
supported template families (non-financial, bank, securities) are rejected.

Plan: T1, week 2.
"""
