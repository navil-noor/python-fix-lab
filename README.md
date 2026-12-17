# Python Fix Lab - Practical Python Debugging & Code Repair

20 realistic Python debugging case files across **Data/CLI scripts** and **Backend/API handlers**. No video walkthroughs or syntax drills, just broken code, a bug ticket, and a failing `pytest` suite.

## Why This Exists

Most tutorials teach greenfield coding: starting from an empty file where everything works on the first try. In real work, much of your time goes into reading unfamiliar code, investigating symptoms, isolating root causes, and verifying fixes without breaking existing behavior.

Each lab gives you a short bug ticket, a small Python implementation with a real flaw, and a `pytest` test suite that fails until you fix the root cause.

## Why Use a Virtual Environment (`.venv`)?

Using a virtual environment isolates project dependencies (such as `pytest`) inside `.venv/` instead of installing them globally on your machine. This keeps your system Python clean and avoids version conflicts across projects.

## Setup & Usage

### First-Time Setup

#### Linux / macOS / WSL (Ubuntu)

```bash
git clone git@github.com:navil-noor/python-fix-lab.git
cd python-fix-lab
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

#### Windows (PowerShell or Command Prompt)

```powershell
git clone git@github.com:navil-noor/python-fix-lab.git
cd python-fix-lab
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Every Subsequent Session (After Setup Is Done)
You do not need to recreate `.venv` or re-run `pip install` every time you open a new terminal. Just navigate to the repo and activate `.venv`:

#### Linux / macOS / WSL (Ubuntu)

```bash
cd python-fix-lab
source .venv/bin/activate
```

#### Windows (PowerShell or Command Prompt)

```powershell
cd python-fix-lab
.venv\Scripts\activate
```

#### Running a Lab

Run `pytest` on a case folder to see the failing checks first:

```bash
pytest track-a-data-cli/01-penny-drift
```

Inspect the lab's `README.md`, fix the bug in `app.py` without editing `test_solution.py`, and re-run `pytest` until all tests pass.

## Cases Index

### Track A: Data & CLI

| # | Case Folder | Bug / Failure Mode | Test Command |
|---|---|---|---|
| A-01 | `track-a-data-cli/01-penny-drift` | Financial / rounding drift | `pytest track-a-data-cli/01-penny-drift` |
| A-02 | `track-a-data-cli/02-silent-log-drops` | Silent log drops | `pytest track-a-data-cli/02-silent-log-drops` |
| A-03 | `track-a-data-cli/03-leaky-config-merge` | Leaky config merge | `pytest track-a-data-cli/03-leaky-config-merge` |
| A-04 | `track-a-data-cli/04-partial-batch-rename` | Mid-batch collision leaves partial renames on disk | `pytest track-a-data-cli/04-partial-batch-rename` |
| A-05 | `track-a-data-cli/05-dst-shift-export` | UTC date bucketing shifts local / DST timestamps into wrong day | `pytest track-a-data-cli/05-dst-shift-export` |
| A-06 | `track-a-data-cli/06-memory-spike-counter` | Two-pass iteration exhausts single-pass generators/iterators | `pytest track-a-data-cli/06-memory-spike-counter` |
| A-07 | `track-a-data-cli/07-empty-source-wipe` | Empty source silently wipes records when `allow_empty=False` | `pytest track-a-data-cli/07-empty-source-wipe` |
| A-08 | `track-a-data-cli/08-atomic-temp-write` | Direct `"w"` truncation destroys existing file before validation fails | `pytest track-a-data-cli/08-atomic-temp-write` |
| A-09 | `track-a-data-cli/09-recursive-symlink-loop` | Unbounded recursion on directory symlink cycles (`RecursionError`) | `pytest track-a-data-cli/09-recursive-symlink-loop` |
| A-10 | `track-a-data-cli/10-cli-exit-code-mask` | Subprocess runner masks non-zero exit codes as `0` | `pytest track-a-data-cli/10-cli-exit-code-mask` |

### Track B: Backend & API

| # | Case Folder | Bug / Failure Mode | Test Command |
|---|---|---|---|
| B-01 | `track-b-backend-api/01-pagination-duplicates` | Pagination duplicates / offsets | `pytest track-b-backend-api/01-pagination-duplicates` |
| B-02 | `track-b-backend-api/02-webhook-hmac-trap` | Assumes `str` payload and crashes on `bytes` (`AttributeError`) | `pytest track-b-backend-api/02-webhook-hmac-trap` |
| B-03 | `track-b-backend-api/03-quota-race-condition` | Unsynchronized read-modify-write lets concurrent bursts exceed quota | `pytest track-b-backend-api/03-quota-race-condition` |
| B-04 | `track-b-backend-api/04-stale-cache-key` | Cache key omits `currency`, returning stale price across currencies | `pytest track-b-backend-api/04-stale-cache-key` |
| B-05 | `track-b-backend-api/05-partial-retry-side-effect` | Retry clears/re-runs already-completed steps from index `0` | `pytest track-b-backend-api/05-partial-retry-side-effect` |

## License

This project is licensed under the [MIT License](LICENSE).