"""Parse simple INI files into nested dicts."""
from typing import Dict


def parse_ini(text: str) -> Dict[str, Dict[str, str]]:
    sections: Dict[str, Dict[str, str]] = {"DEFAULT": {}}
    current = "DEFAULT"
    for raw in text.splitlines():
        line = raw.split(";", 1)[0].split("#", 1)[0].strip()
        if not line:
            continue
        if line.startswith("[") and line.endswith("]"):
            current = line[1:-1].strip()
            sections.setdefault(current, {})
        elif "=" in line:
            key, _, value = line.partition("=")
            sections[current][key.strip()] = value.strip()
    return sections


def flatten(sections: Dict[str, Dict[str, str]], sep: str = ".") -> Dict[str, str]:
    flat: Dict[str, str] = {}
    for section, items in sections.items():
        for key, value in items.items():
            prefix = "" if section == "DEFAULT" else section + sep
            flat[prefix + key] = value
    return flat


def get(sections, section: str, key: str, default=None):
    return sections.get(section, {}).get(key, default)
