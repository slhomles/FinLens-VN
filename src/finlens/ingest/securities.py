"""Securities master job.

Purpose: maintain silver `securities_history` as SCD type 2 (exchange, price
band, sector, statement template family, valid_from / valid_to), including the
HNX-to-HOSE transfer effective 28/12/2026, so a lookup as of any date returns
the attributes valid on that date.

Plan: T1, week 2.
"""
