# Case A-03: Leaky Config Merge

## Bug Report
CLI config overrides from one command invocation bleed into later invocations using the same base configuration.

## Reproduction
Run `pytest track-a-data-cli/03-leaky-config-merge` to see the failing test cases.

## Acceptance Criteria
`merge_config` returns a merged dict with overrides applied without mutating the caller's input dicts or leaking nested list mutations across calls, and `test_solution.py` stays untouched.