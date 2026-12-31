"""Price adjustment.

Purpose: compute adjustment factors from corporate actions (stock dividends,
bonus shares, cash dividends) on their ex-dates and write silver
`adjustment_factors`. Raw prices are never modified, and an adjusted series
as of a past date only applies the events known by that date.

Plan: T1, week 3.
"""
