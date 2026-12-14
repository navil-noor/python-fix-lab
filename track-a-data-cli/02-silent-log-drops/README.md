# Case A-02: Silent Log Drops

## Bug Report
On-call engineers noticed that error alerts show the top-level `ERROR` message, but multiline stack traces right underneath are missing—making production incidents much harder to diagnose.

## Reproduction
Run `pytest track-a-data-cli/02-silent-log-drops` to see the failing test cases.

## Acceptance Criteria
1. Parse log lines matching `YYYY-MM-DD HH:MM:SS ERROR <message>` into dicts with keys:
   - `"timestamp"`: str (e.g. `"2026-12-14 10:00:05"`)
   - `"message"`: str (e.g. `"Payment failed"`)
   - `"details"`: list[str] containing any immediately following continuation/traceback lines (stripped of trailing `\r\n`).
2. Ignore non-`ERROR` log entries (such as `INFO` or `WARNING`) and any continuation lines belonging to them.
3. Do not modify `test_solution.py`.