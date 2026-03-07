"""Deep-merge dictionaries and access nested paths."""
from typing import Any, Dict


def deep_merge(base: Dict, override: Dict) -> Dict:
    """Recursively merge `override` into a copy of `base`."""
    result = dict(base)
    for key, value in override.items():
        if (key in result and isinstance(result[key], dict)
                and isinstance(value, dict)):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def get_path(data: Dict, path: str, default: Any = None, sep: str = ".") -> Any:
    cur: Any = data
    for part in path.split(sep):
        if not isinstance(cur, dict) or part not in cur:
            return default
        cur = cur[part]
    return cur


def set_path(data: Dict, path: str, value: Any, sep: str = ".") -> Dict:
    cur = data
    parts = path.split(sep)
    for part in parts[:-1]:
        cur = cur.setdefault(part, {})
    cur[parts[-1]] = value
    return data
