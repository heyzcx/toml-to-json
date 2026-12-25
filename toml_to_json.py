#!/usr/bin/env python3
"""Convert TOML to JSON from the terminal.

Reads a TOML file (or stdin), parses it with the standard library
``tomllib`` module (Python 3.11+), and writes JSON to stdout or a file.
TOML date/time values become ISO 8601 strings, since JSON has no
native date type. No third-party dependencies.
"""

import argparse
import datetime
import json
import sys
import tomllib


def _json_default(value):
    """Serialize TOML date/time values as ISO 8601 strings."""
    if isinstance(value, (datetime.datetime, datetime.date, datetime.time)):
        return value.isoformat()
    raise TypeError(f"not JSON serializable: {type(value).__name__}")


def convert(toml_bytes, *, indent=2, sort_keys=False, compact=False):
    """Parse TOML bytes and return a JSON string.

    Raises tomllib.TOMLDecodeError on invalid TOML.
    """
    data = tomllib.loads(toml_bytes.decode("utf-8"))
    if compact:
        return json.dumps(
            data, ensure_ascii=False, separators=(",", ":"),
            sort_keys=sort_keys, default=_json_default,
        )
    return json.dumps(
        data, ensure_ascii=False, indent=indent,
        sort_keys=sort_keys, default=_json_default,
    )


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="toml-to-json",
        description="Convert a TOML file to JSON (stdin when no file is given).",
    )
    parser.add_argument("input", nargs="?", default="-",
                        help="TOML file to convert, or '-' for stdin (default)")
    parser.add_argument("-o", "--output",
                        help="write JSON to this file instead of stdout")
    parser.add_argument("--indent", type=int, default=2,
                        help="JSON indent width (default: 2)")
    parser.add_argument("--compact", action="store_true",
                        help="emit minified single-line JSON")
    parser.add_argument("--sort-keys", action="store_true",
                        help="sort object keys alphabetically")
    args = parser.parse_args(argv)

    try:
        if args.input == "-":
            raw = sys.stdin.buffer.read()
        else:
            with open(args.input, "rb") as fh:
                raw = fh.read()
    except OSError as exc:
        print(f"error: cannot read {args.input}: {exc.strerror}", file=sys.stderr)
        return 2

    try:
        text = convert(raw, indent=args.indent, sort_keys=args.sort_keys,
                       compact=args.compact)
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as exc:
        print(f"error: invalid TOML: {exc}", file=sys.stderr)
        return 2

    if args.output:
        try:
            with open(args.output, "w", encoding="utf-8") as fh:
                fh.write(text + "\n")
        except OSError as exc:
            print(f"error: cannot write {args.output}: {exc.strerror}",
                  file=sys.stderr)
            return 2
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
