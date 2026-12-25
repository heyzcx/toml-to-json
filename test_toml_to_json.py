#!/usr/bin/env python3
"""Tests for toml_to_json. Run: python3 -m unittest -v"""

import json
import tomllib
import unittest

from toml_to_json import convert

SAMPLE = b"""
title = "demo"
port = 8080
ratio = 0.75
enabled = true
tags = ["a", "b"]
created = 2026-12-25T09:59:00Z

[owner]
name = "heyzcx"
"""


class ConvertTest(unittest.TestCase):
    def test_basic_types(self):
        data = json.loads(convert(SAMPLE))
        self.assertEqual(data["title"], "demo")
        self.assertEqual(data["port"], 8080)
        self.assertEqual(data["ratio"], 0.75)
        self.assertIs(data["enabled"], True)
        self.assertEqual(data["tags"], ["a", "b"])
        self.assertEqual(data["owner"], {"name": "heyzcx"})

    def test_datetime_becomes_iso_string(self):
        data = json.loads(convert(SAMPLE))
        self.assertEqual(data["created"], "2026-12-25T09:59:00+00:00")

    def test_compact_is_single_line(self):
        text = convert(SAMPLE, compact=True)
        self.assertNotIn("\n", text)
        self.assertEqual(json.loads(text)["port"], 8080)

    def test_sort_keys(self):
        text = convert(b"b = 1\na = 2\n", sort_keys=True, compact=True)
        self.assertEqual(text, '{"a":2,"b":1}')

    def test_invalid_toml_raises(self):
        with self.assertRaises(tomllib.TOMLDecodeError):
            convert(b"this is = = not toml")


if __name__ == "__main__":
    unittest.main()
