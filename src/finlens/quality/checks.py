"""Quality checks.

Purpose: after each run, verify freshness (the latest trading day is present
after the cutoff hour), row counts and key uniqueness. Send one alert per
incident, not one per run, and stay silent on non-trading days.

Plan: T1, week 4.
"""
