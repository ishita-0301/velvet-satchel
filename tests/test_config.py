from confkit.config import Config


def test_from_env():
    cfg = Config.from_env("PORT=8080\nDEBUG=true\n")
    assert cfg.get("PORT") == 8080
    assert cfg.get("DEBUG") is True


def test_from_ini():
    cfg = Config.from_ini("[server]\nport = 80\n")
    assert cfg.get("server.port") == 80


def test_merge_and_default():
    cfg = Config({"a": 1}).merge({"b": 2})
    assert cfg.get("b") == 2
    assert cfg.get("missing", "x") == "x"
