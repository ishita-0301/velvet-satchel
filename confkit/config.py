"""A convenience Config facade over a nested dict."""
from typing import Any, Dict

from confkit.coerce import coerce_mapping
from confkit.dotenv import parse_env
from confkit.ini import parse_ini
from confkit.merge import deep_merge, get_path


class Config:
    """A view over configuration data with dotted access and merging."""

    def __init__(self, data: Dict = None) -> None:
        self._data: Dict[str, Any] = dict(data or {})

    def get(self, path: str, default: Any = None) -> Any:
        return get_path(self._data, path, default)

    def merge(self, other: Dict) -> "Config":
        return Config(deep_merge(self._data, other))

    def as_dict(self) -> Dict:
        return dict(self._data)

    @classmethod
    def from_env(cls, text: str) -> "Config":
        return cls(coerce_mapping(parse_env(text)))

    @classmethod
    def from_ini(cls, text: str) -> "Config":
        sections = parse_ini(text)
        nested = {s: coerce_mapping(v) for s, v in sections.items() if v}
        nested.update(nested.pop("DEFAULT", {}))
        return cls(nested)
