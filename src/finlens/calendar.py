"""Trading calendar.

Purpose: tell whether a date is a trading day on the Vietnamese market
(weekends plus config/market_holidays.yaml) and find the previous trading
day, so ingestion and freshness checks never treat a holiday as missing data.

Plan: T1, week 2.
"""
