from app import parse_errors


def test_single_error_with_traceback():
    logs = [
        "2026-12-14 10:00:01 INFO Worker ready\n",
        "2026-12-14 10:00:05 ERROR Payment failed\n",
        "Traceback (most recent call last):\n",
        '  File "billing.py", line 42, in charge\n',
        "TimeoutError: Gateway timed out\n",
        "2026-12-14 10:00:09 INFO Recovered\n",
    ]
    assert parse_errors(logs) == [
        {
            "timestamp": "2026-12-14 10:00:05",
            "message": "Payment failed",
            "details": [
                "Traceback (most recent call last):",
                '  File "billing.py", line 42, in charge',
                "TimeoutError: Gateway timed out",
            ],
        }
    ]


def test_ignores_info_multiline_blocks():
    logs = [
        "2026-12-14 11:00:00 INFO Multiline status\n",
        "  detail line that should not leak\n",
        "2026-12-14 11:01:00 ERROR Disk full\n",
    ]
    assert parse_errors(logs) == [
        {
            "timestamp": "2026-12-14 11:01:00",
            "message": "Disk full",
            "details": [],
        }
    ]


def test_multiple_errors_in_sequence():
    logs = [
        "2026-12-14 12:00:00 ERROR First failure\n",
        "  line 1\n",
        "2026-12-14 12:00:02 ERROR Second failure\n",
        "  line 2\n",
    ]
    result = parse_errors(logs)
    assert len(result) == 2
    assert result[0]["details"] == ["  line 1"]
    assert result[1]["details"] == ["  line 2"]