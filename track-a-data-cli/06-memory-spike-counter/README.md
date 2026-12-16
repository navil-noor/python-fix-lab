# Case A-06: Memory Spike Counter

## Bug Report
An event counter works on small lists in tests, but returns `0` when fed a streaming generator or file line iterator in production.

## Reproduction
Run `pytest track-a-data-cli/06-memory-spike-counter` to see the failing test cases.

## Acceptance Criteria
`count_events(lines, event_type)` counts matching events in a single streaming pass over `lines` (case-insensitive prefix `f"{event_type.upper()}:"`), works with single-pass iterators/generators, and leaves `test_solution.py` untouched.