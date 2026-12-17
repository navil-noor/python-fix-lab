# Case A-10: CLI Exit Code Mask

## Bug Report
A CLI wrapper script masks non-zero exit codes and reports exit status `0` even when the underlying command fails.

## Reproduction
Run `pytest track-a-data-cli/10-cli-exit-code-mask` to see the failing test cases.

## Acceptance Criteria
`run_cli_command(cmd)` executes `cmd`, captures stdout, preserves non-zero exit codes accurately in `(returncode, stdout)`, and leaves `test_solution.py` untouched.