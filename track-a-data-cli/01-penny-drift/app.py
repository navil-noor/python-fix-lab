def split_expense(total_amount: str, num_people: int) -> list[str]:
    """Split an expense string (e.g. '10.00') across num_people."""
    if num_people <= 0:
        raise ValueError("num_people must be greater than zero")

    # BUG: Binary float division + independent rounding loses or gains cents
    raw_total = float(total_amount)
    per_person = round(raw_total / num_people, 2)
    return [f"{per_person:.2f}" for _ in range(num_people)]