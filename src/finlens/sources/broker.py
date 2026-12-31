"""Broker data API adapter.

Purpose: fetch prices, index data and the securities list from the broker API
chosen in docs/decisions/0001-price-source.md (for example SSI FastConnect
Data): authentication, token refresh, retries with backoff, rate limiting,
and handing raw payloads to the bronze layer unchanged.

Plan: T1, week 2.
"""
