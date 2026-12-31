# Data contracts (T1)

Purpose: define every table FinLens writes in T1 - keys, column types and the meaning of each timestamp - so ingestion, dbt models and the digest all agree on one shape.

Tables to document in T1, week 1:

- `prices_daily` (silver)
- `market_daily` (silver)
- `securities_history` (silver, SCD type 2)
- `watchlist_history` (silver, SCD type 2)
- `corporate_actions` (silver)
- `adjustment_factors` (silver)
- `valuation_inputs` (silver)
- `prices_adjusted`, `valuation_snapshot`, `weekly_moves` (gold, built by dbt)
