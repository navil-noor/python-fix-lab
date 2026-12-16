import pytest
from app import RetryableError, run_with_retries


def test_completed_steps_not_reexecuted_on_retry():
    executions: list[str] = []
    fail_second_once = {"should_fail": True}

    def reserve_inventory():
        executions.append("reserve_inventory")

    def charge_card():
        executions.append("charge_card")
        if fail_second_once["should_fail"]:
            fail_second_once["should_fail"] = False
            raise RetryableError("gateway timeout")

    def send_receipt():
        executions.append("send_receipt")

    steps = [
        ("reserve_inventory", reserve_inventory),
        ("charge_card", charge_card),
        ("send_receipt", send_receipt),
    ]

    completed = run_with_retries(steps, max_retries=2)

    assert completed == ["reserve_inventory", "charge_card", "send_receipt"]
    assert executions.count("reserve_inventory") == 1
    assert executions.count("charge_card") == 2
    assert executions.count("send_receipt") == 1


def test_raises_after_exhausting_retries():
    def always_fails():
        raise RetryableError("still down")

    with pytest.raises(RetryableError):
        run_with_retries([("flaky_step", always_fails)], max_retries=1)