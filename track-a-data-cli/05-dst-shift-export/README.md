# Case A-05: DST Shift Export

## Bug Report
Daily CSV exports bucket late-evening events into the wrong calendar day around timezone and Daylight Saving Time boundaries.

## Reproduction
Run `pytest track-a-data-cli/05-dst-shift-export` to see the failing test cases.

## Acceptance Criteria
`bucket_by_local_day(timestamps, tz_name)` converts timestamps into `tz_name`, groups them by local `YYYY-MM-DD` date in a dict mapping date strings to sorted timestamp strings, and leaves `test_solution.py` untouched.