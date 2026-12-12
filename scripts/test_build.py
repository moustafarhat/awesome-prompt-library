"""Regression checks for the CSV export; run python -m unittest discover -s scripts."""
import csv
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import build


class CsvExportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        folder = self.root / "prompts" / "01-sample"
        self.sections = [{
            "meta": {"title": "Sample, café", "heading": "Sample"},
            "items": [
                {"meta": {"id": "1.1", "title": 'A "quoted" title'},
                 "body": '~~~\nnotes\n~~~\n' + chr(96) * 3 + '\nhello, {{name}}\n"café" {{name}}\n' + chr(96) * 3,
                 "path": folder / "01-example.md"},
                {"meta": {"title": "Guide"}, "body": "Not a prompt",
                 "path": folder / "02-guide.md"},
            ],
        }]

    def test_csv_matches_json_and_round_trips(self):
        with patch.object(build, "ROOT", self.root):
            text = build.render_csv(self.sections)
            self.assertTrue(text.startswith("\ufeff"))
            rows = list(csv.DictReader(io.StringIO(text[1:])))
            records = json.loads(build.render_json(self.sections))
        self.assertEqual(len(rows), 1)
        self.assertEqual(list(rows[0]), ["id", "title", "category", "prompt", "variables"])
        for field in ("id", "title", "category", "prompt"):
            self.assertEqual(rows[0][field], records[0][field])
        self.assertEqual(json.loads(rows[0]["variables"]), ["name"])
        self.assertEqual(rows[0]["prompt"], 'hello, {{name}}\n"café" {{name}}')

    def test_check_detects_missing_and_stale_csv_without_writing(self):
        with patch.object(build, "ROOT", self.root), \
             patch.object(build, "load", return_value=self.sections), \
             patch.object(build, "validate", return_value=[]), \
             patch.object(build, "render_readme", return_value="readme\n"):
            with patch.object(sys, "argv", ["build.py"]):
                self.assertEqual(build.main(), 0)
            target = self.root / "prompts.csv"
            expected = target.read_text(encoding="utf-8")
            with patch.object(sys, "argv", ["build.py", "--check"]):
                self.assertEqual(build.main(), 0)
                target.write_text("stale\n", encoding="utf-8")
                self.assertEqual(build.main(), 1)
                self.assertEqual(target.read_text(encoding="utf-8"), "stale\n")
                target.unlink()
                self.assertEqual(build.main(), 1)
                self.assertFalse(target.exists())
            with patch.object(sys, "argv", ["build.py"]):
                self.assertEqual(build.main(), 0)
            self.assertEqual(target.read_text(encoding="utf-8"), expected)


if __name__ == "__main__":
    unittest.main()
