"""Quality check tests.

Purpose: check that no alert is sent on weekends or market holidays; that
missing data for the latest trading day after the cutoff hour sends exactly
one alert per incident (a second run the same evening sends none); and that
duplicate keys are reported.

Plan: T1, week 4.
"""
