"""confkit: a stdlib-only configuration parsing toolkit."""

__version__ = "0.1.0"

from confkit import (
    errors, coerce, dotenv, ini, csvkit, merge, schema, config,
)

__all__ = [
    "errors", "coerce", "dotenv", "ini",
    "csvkit", "merge", "schema", "config",
]
