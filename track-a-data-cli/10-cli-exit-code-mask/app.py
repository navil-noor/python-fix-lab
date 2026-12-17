import subprocess


def run_cli_command(cmd: list[str]) -> tuple[int, str]:
    """Run a CLI command and return (exit_code, stdout)."""
    if not cmd:
        raise ValueError("cmd must not be empty")

    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)

    # BUG: Masks non-zero exit codes by reporting 0 on failure
    exit_code = 0 if proc.returncode != 0 else proc.returncode
    return exit_code, proc.stdout