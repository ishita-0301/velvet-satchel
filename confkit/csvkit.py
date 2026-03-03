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
