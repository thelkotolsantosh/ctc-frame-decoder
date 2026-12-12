"""Regression coverage for a custom blank separating repeated labels.

Run from the project root with
    python decode.py examples/custom_blank.csv --blank gap
"""

import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
ARGS = [
    'decode.py',
    'examples/custom_blank.csv',
    '--blank',
    'gap',
]


class CommandLineTest(unittest.TestCase):
    def run_cli(self, args):
        return subprocess.run(
            [sys.executable, "-X", "utf8", *args],
            cwd=ROOT, capture_output=True, encoding="utf-8", timeout=10,
        )

    def test_custom_blank_report(self):
        result = self.run_cli(ARGS)
        self.assertEqual(result.returncode, 0, result.stderr)
        expected = (
            {'frames': 6,
             'tokens': ['A', 'A'],
             'spans': [{'token': 'A', 'start': 1, 'stop': 3},
                       {'token': 'A', 'start': 4, 'stop': 5}]}
        )
        self.assertEqual(json.loads(result.stdout), expected)

    def test_missing_input_reports_error_without_partial_output(self):
        args = ARGS.copy()
        args[1] = "examples/missing-input.csv"
        result = self.run_cli(args)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertTrue(result.stderr.strip())
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
