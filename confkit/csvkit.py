"""Lightweight CSV helpers built on the stdlib csv module."""
import csv
import io
from typing import Dict, List

from confkit.coerce import autocast


def parse_csv(text: str, infer: bool = False) -> List[Dict[str, object]]:
    reader = csv.DictReader(io.StringIO(text))
    rows: List[Dict[str, object]] = []
    for row in reader:
        if infer:
            row = {k: autocast(v) for k, v in row.items()}
        rows.append(dict(row))
    return rows


def to_csv(rows: List[Dict[str, object]]) -> str:
    if not rows:
        return ""
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def select_columns(rows, columns: List[str]):
    return [{c: row.get(c) for c in columns} for row in rows]
