# Case B-03: Quota Race Condition

## Bug Report
Under concurrent burst traffic, API keys can exceed their per-window request quota because checking remaining quota and recording usage are not atomic.

## Reproduction
Run `pytest track-b-backend-api/03-quota-race-condition` to see the failing test cases.

## Acceptance Criteria
`QuotaLimiter.allow_request(key)` enforces `limit` requests per `key` safely under concurrent threads without exceeding `limit`, and `test_solution.py` stays untouched.