"""Parse and emit .env-style files."""
from typing import Dict


def parse_env(text: str) -> Dict[str, str]:
    """Parse KEY=VALUE lines, ignoring blanks and # comments."""
    result: Dict[str, str] = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export "):]
        key, sep, value = line.partition("=")
        if not sep:
            continue
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        result[key.strip()] = value
    return result


def load_env(path: str) -> Dict[str, str]:
    with open(path, encoding="utf-8") as f:
        return parse_env(f.read())
