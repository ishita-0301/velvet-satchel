from confkit.merge import deep_merge, get_path, set_path


def test_deep_merge():
    a = {"x": {"a": 1, "b": 2}, "y": 1}
    b = {"x": {"b": 3, "c": 4}}
    assert deep_merge(a, b) == {"x": {"a": 1, "b": 3, "c": 4}, "y": 1}


def test_get_path():
    assert get_path({"a": {"b": 5}}, "a.b") == 5
    assert get_path({"a": {}}, "a.b.c", "d") == "d"


def test_set_path():
    assert set_path({}, "a.b.c", 9) == {"a": {"b": {"c": 9}}}
