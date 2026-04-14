"""A very small dict schema validator."""
from typing import Dict

from confkit.errors import ValidationError

_TYPES = {"int": int, "float": float, "str": str, "bool": bool, "list": list}


def validate(data: Dict, schema: Dict) -> Dict:
    """Validate `data` against `schema`.

    `schema` maps field -> {"type": "int", "required": True}. Returns `data`
    unchanged on success; raises ValidationError otherwise.
    """
    for field, rules in schema.items():
        if field not in data:
            if rules.get("required"):
                raise ValidationError("missing required field: %s" % field)
            continue
        expected = _TYPES.get(rules.get("type"))
        if expected is not None and not isinstance(data[field], expected):
            raise ValidationError("field %r must be %s" % (field, rules["type"]))
    return data
