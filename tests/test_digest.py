"""Digest tests.

Purpose: check that a run at 06:30 on Monday, Vietnam time (23:30 UTC on
Sunday), reports the week that just ended in Vietnam time; that a ticker
without trades shows "no trading"; that unverified valuation inputs carry
their label; and that a long message is split under Telegram's size limit.

Plan: T1, week 2 (valuation labels in week 3).
"""
