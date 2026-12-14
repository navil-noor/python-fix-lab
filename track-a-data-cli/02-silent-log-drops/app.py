import re

LOG_LINE_RE = re.compile(
    r"^(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (?P<level>[A-Z]+) (?P<message>.*)$"
)


def parse_errors(lines: list[str]) -> list[dict]:
    """Parse ERROR entries and any attached multiline details from log lines."""
    errors: list[dict] = []

    for raw_line in lines:
        line = raw_line.rstrip("\r\n")
        match = LOG_LINE_RE.match(line)
        if match:
            if match.group("level") == "ERROR":
                # BUG: Continuation/traceback lines following an ERROR line are dropped
                errors.append(
                    {
                        "timestamp": match.group("timestamp"),
                        "message": match.group("message"),
                        "details": [],
                    }
                )

    return errors