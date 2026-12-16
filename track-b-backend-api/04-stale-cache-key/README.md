# Case B-04: Stale Cache Key

## Bug Report
A price lookup helper caches results per `item_id` and returns stale prices when requested in a different currency.

## Reproduction
Run `pytest track-b-backend-api/04-stale-cache-key` to see the failing test cases.

## Acceptance Criteria
`PriceCache.get_price(item_id, currency)` includes both `item_id` and `currency` in its cache key without poisoning other currencies, and `test_solution.py` stays untouched.