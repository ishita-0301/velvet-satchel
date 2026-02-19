"""Coerce string values into Python types."""
from typing import Any

_TRUE = {"1", "true", "yes", "on", "y", "t"}
_FALSE = {"0", "false", "no", "off", "n", "f"}


def to_bool(value: str) -> bool:
    v = str(value).strip().lower()
    if v in _TRUE:
        return True
    if v in _FALSE:
        return False
    raise ValueError("not a boolean: %r" % value)


def to_int(value: str) -> int:
    return int(str(value).strip())


def to_float(value: str) -> float:
    return float(str(value).strip())


def autocast(value: str) -> Any:
    """Best-effort cast: bool -> int -> float -> str."""
    for caster in (to_bool, to_int, to_float):
        try:
            return caster(value)
        except (ValueError, TypeError):
            continue
    return value


def to_list(value: str, sep: str = ",") -> list:
    return [item.strip() for item in str(value).split(sep) if item.strip()]


def coerce_mapping(mapping: dict) -> dict:
    """Apply autocast to every string value in a flat mapping."""
    return {k: autocast(v) if isinstance(v, str) else v
            for k, v in mapping.items()}
