# Case A-07: Empty Source Wipe

## Bug Report
A sync job fed an empty source list silently wipes out existing target records instead of aborting.

## Reproduction
Run `pytest track-a-data-cli/07-empty-source-wipe` to see the failing test cases.

## Acceptance Criteria
`sync_records(source_rows, target_rows, allow_empty=False)` raises `ValueError` when `source_rows` is empty and `allow_empty` is `False`, returns `[]` when `allow_empty` is `True`, and leaves `test_solution.py` untouched.