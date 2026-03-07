from confkit.csvkit import parse_csv, to_csv, select_columns

CSV = "name,age\nAlice,30\nBob,25\n"


def test_parse():
    rows = parse_csv(CSV)
    assert rows[0] == {"name": "Alice", "age": "30"}


def test_parse_infer():
    rows = parse_csv(CSV, infer=True)
    assert rows[0]["age"] == 30


def test_select():
    rows = parse_csv(CSV)
    assert select_columns(rows, ["name"]) == [{"name": "Alice"}, {"name": "Bob"}]


def test_to_csv_roundtrip():
    rows = parse_csv(CSV)
    assert parse_csv(to_csv(rows)) == rows
