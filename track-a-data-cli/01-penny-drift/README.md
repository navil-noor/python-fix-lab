# # Case A-01: Penny Drift

## Bug report

Splitting a bill evenly across team members sometimes drifts from the original total by €0.01 or €0.02.

## Reproduction
Run `pytest track-a-data-cli/01-penny-drift` to see the failing test cases.

## Acceptance Criteria

Individual shares must sum to the exact original total, remainder cents go €0.01 at a time to the first `N` people, and `test_solution.py` stays untouched.