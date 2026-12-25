# toml-to-json

Convert TOML to JSON from the terminal. Zero-dependency Python CLI —
parsing uses the standard library `tomllib` module (Python 3.11+).

TOML date/time values are emitted as ISO 8601 strings, since JSON has
no native date type.

## Install

No installation needed. Clone the repo and run the script, or copy
`toml_to_json.py` anywhere on your `PATH`:

```sh
git clone https://github.com/heyzcx/toml-to-json.git
cd toml-to-json
python3 toml_to_json.py --help
```

## Usage

```sh
# Convert a file, pretty-printed to stdout
python3 toml_to_json.py config.toml

# Read from stdin
cat config.toml | python3 toml_to_json.py

# Minified single-line JSON, keys sorted
python3 toml_to_json.py --compact --sort-keys config.toml

# Write to a file with 4-space indent
python3 toml_to_json.py --indent 4 -o config.json config.toml
```

Invalid TOML (or an unreadable input file) prints an error to stderr
and exits with status 2, so it is safe to use in scripts and pipelines.

## Example

Input `config.toml`:

```toml
title = "demo"
port = 8080
created = 2026-12-25T09:59:00Z

[owner]
name = "heyzcx"
```

Output:

```json
{
  "title": "demo",
  "port": 8080,
  "created": "2026-12-25T09:59:00+00:00",
  "owner": {
    "name": "heyzcx"
  }
}
```

## Tests

```sh
python3 -m unittest -v
```
