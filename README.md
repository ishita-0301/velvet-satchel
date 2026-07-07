# Data Parsing Toolkit

A small configuration and data parsing toolkit: `.env`, INI, and CSV parsing,
type coercion, deep-merging, and schema validation — all on the Python
standard library.

## Modules
- `confkit.coerce` — string-to-type coercion
- `confkit.dotenv` — `.env` parsing/dumping
- `confkit.ini` — INI parsing
- `confkit.csvkit` — CSV read/write with type inference
- `confkit.merge` — deep-merge and dotted paths
- `confkit.schema` — lightweight validation
- `confkit.config` — a unified `Config` facade

## Install
```bash
pip install -e .
```

## Usage

```python
from confkit.config import Config

cfg = Config.from_env("PORT=8080\nDEBUG=true\n")
print(cfg.get("PORT"))     # 8080 (int)
print(cfg.get("DEBUG"))    # True (bool)
```

## Supported formats

| Format | Reader              | Notes                          |
|--------|---------------------|--------------------------------|
| `.env` | `dotenv.parse_env`  | quotes, comments, `export`     |
| INI    | `ini.parse_ini`     | sections, inline comments      |
| CSV    | `csvkit.parse_csv`  | optional type inference        |
