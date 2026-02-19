from confkit.coerce import (
    to_bool, to_int, autocast, to_list, coerce_mapping,
)


def test_to_bool():
    assert to_bool("yes") is True
    assert to_bool("OFF") is False


def test_autocast():
    assert autocast("42") == 42
    assert autocast("3.5") == 3.5
    assert autocast("true") is True
    assert autocast("hello") == "hello"


def test_to_list():
    assert to_list("a, b ,c") == ["a", "b", "c"]


def test_coerce_mapping():
    assert coerce_mapping({"n": "10", "s": "x"}) == {"n": 10, "s": "x"}
