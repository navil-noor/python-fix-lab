# Case A-08: Atomic Temp Write

## Bug Report
Writing output directly to the destination file truncates existing valid data when a write error happens mid-way.

## Reproduction
Run `pytest track-a-data-cli/08-atomic-temp-write` to see the failing test cases.

## Acceptance Criteria
`write_atomic(target_path, content)` rejects invalid content containing NUL bytes (`\x00`) with `ValueError` without truncating an existing target file, writes valid content cleanly, and leaves `test_solution.py` untouched.