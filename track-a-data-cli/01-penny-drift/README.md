## Bug report, reproduction command, and acceptance criteria:

<b>Ticket:</b> Splitting a bill evenly across team members sometimes drifts from the original total by €0.01 or €0.02.

<b>Rule:</b>: Individual shares must sum to the exact original total, remainder cents go €0.01 at a time to the first `N` people, and `test_solution.py` stays untouched.