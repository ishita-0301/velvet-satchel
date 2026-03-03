from confkit.ini import parse_ini, flatten, get

SAMPLE = "[server]\nhost = localhost\nport = 8080  ; inline\n[db]\nname = app\n"


def test_sections():
    ini = parse_ini(SAMPLE)
    assert ini["server"]["host"] == "localhost"
    assert ini["server"]["port"] == "8080"


def test_flatten():
    flat = flatten(parse_ini(SAMPLE))
    assert flat["server.host"] == "localhost"
    assert flat["db.name"] == "app"


def test_get_default():
    assert get(parse_ini(SAMPLE), "server", "missing", "x") == "x"
