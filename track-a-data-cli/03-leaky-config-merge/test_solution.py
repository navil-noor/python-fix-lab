from app import merge_config


def test_applies_overrides_without_mutating_base():
    base = {"timeout": 30, "retries": 2, "format": "json"}
    merged = merge_config(base, {"retries": 5})

    assert merged == {"timeout": 30, "retries": 5, "format": "json"}
    assert base == {"timeout": 30, "retries": 2, "format": "json"}


def test_separate_calls_do_not_bleed_state():
    base = {"timeout": 30, "retries": 2}
    first = merge_config(base, {"timeout": 10})
    second = merge_config(base, None)

    assert first["timeout"] == 10
    assert second == {"timeout": 30, "retries": 2}


def test_nested_list_mutation_isolated():
    base = {"timeout": 30, "tags": ["cli"]}
    merged = merge_config(base, {"tags": ["cli", "fast"]})
    merged["tags"].append("debug")

    assert base["tags"] == ["cli"]