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

## License

This project is licensed under the [MIT License](LICENSE).