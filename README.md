# Python Fix Lab — Practical Python Debugging & Code Repair

20 realistic Python debugging case files across **Data/CLI scripts** and **Backend/API handlers**. No video walkthroughs or syntax drills—just broken code, a bug ticket, and a failing `pytest` suite.

## Quickstart

Clone the repo, create a virtual environment, and install `pytest`:

```bash
git clone git@github.com:navil-noor/python-fix-lab.git
cd python-fix-lab
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run tests for your first case (they should fail initially):

```bash
pytest track-a-data-cli/01-penny-drift
```

Fix the bug inside app.py without modifying test_solution.py, then re-run pytest until all checks pass.