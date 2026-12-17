import sys
from app import run_cli_command


def test_successful_command_returns_zero_and_stdout():
    code, out = run_cli_command([sys.executable, "-c", "print('ok')"])
    assert code == 0
    assert out.strip() == "ok"


def test_failing_command_preserves_nonzero_exit_code():
    code, out = run_cli_command([sys.executable, "-c", "import sys; print('boom'); sys.exit(2)"])
    assert code == 2
    assert out.strip() == "boom"