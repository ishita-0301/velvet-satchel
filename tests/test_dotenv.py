from confkit.dotenv import parse_env, dump_env

SAMPLE = '# comment\nexport A=1\nB="hello world"\nC=\n\nD=x=y\n'


def test_parse():
    env = parse_env(SAMPLE)
    assert env["A"] == "1"
    assert env["B"] == "hello world"
    assert env["C"] == ""
    assert env["D"] == "x=y"


def test_dump_roundtrip():
    text = dump_env({"A": "1", "B": "hello world"})
    assert parse_env(text) == {"A": "1", "B": "hello world"}
