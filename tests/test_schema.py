import pytest

from confkit.schema import validate
from confkit.errors import ValidationError

SCHEMA = {
    "port": {"type": "int", "required": True},
    "name": {"type": "str"},
}


def test_valid():
    assert validate({"port": 80, "name": "x"}, SCHEMA)["port"] == 80


def test_missing_required():
    with pytest.raises(ValidationError):
        validate({"name": "x"}, SCHEMA)


def test_wrong_type():
    with pytest.raises(ValidationError):
        validate({"port": "80"}, SCHEMA)
