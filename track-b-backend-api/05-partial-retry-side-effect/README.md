# Case B-05: Partial Retry Side Effect

## Bug Report
Retrying a failed workflow step re-executes earlier steps that already succeeded, causing duplicate side effects.

## Reproduction
Run `pytest track-b-backend-api/05-partial-retry-side-effect` to see the failing test cases.

## Acceptance Criteria
`run_with_retries(steps, max_retries)` does not re-run steps that already completed before a transient failure, and `test_solution.py` stays untouched.