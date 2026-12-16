# Case A-04: Partial Batch Rename

## Bug Report
Batch file renames that hit a filename collision partway through leave earlier files renamed on disk instead of failing cleanly with no partial changes.

## Reproduction
Run `pytest track-a-data-cli/04-partial-batch-rename` to see the failing test cases.

## Acceptance Criteria
`batch_rename(file_paths, prefix)` either renames all files and returns their new paths or raises `FileExistsError` without leaving partial renames behind, and `test_solution.py` stays untouched.