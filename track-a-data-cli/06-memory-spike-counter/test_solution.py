from app import count_events


def test_counts_matching_events_case_insensitively():
    lines = [
        "INFO: startup complete\n",
        "ERROR: db connection refused\n",
        "error: timeout waiting for lock\n",
        "WARN: high latency\n",
    ]
    assert count_events(lines, "error") == 2


def test_works_with_single_pass_generator():
    def stream():
        yield "INFO: ok\n"
        yield "ERROR: out of memory\n"
        yield "ERROR: worker exited\n"

    assert count_events(stream(), "ERROR") == 2
