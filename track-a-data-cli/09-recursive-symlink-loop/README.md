# Case A-09: Recursive Symlink Loop

## Bug Report
Walking a directory tree crashes with `RecursionError` when a symlinked directory creates a cycle back to an earlier folder.

## Reproduction
Run `pytest track-a-data-cli/09-recursive-symlink-loop` to see the failing test cases.

## Acceptance Criteria
`collect_files(root_dir)` avoids infinite recursion on symlink loops, returns sorted relative file paths without duplicates, and leaves `test_solution.py` untouched.