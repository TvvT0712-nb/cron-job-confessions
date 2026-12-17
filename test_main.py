import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPECTED = (
    "I knew monthly; I was lonely, not broken. Sorry—this apology's on the "
    "same every-minute cron: 1,440 copies today. Starting now."
)


class EntryTest(unittest.TestCase):
    def run_main(self, out_dir):
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(out_dir))
        subprocess.run(
            [sys.executable, "-P", "-s", str(ROOT / "main.py")],
            check=True, env=env, cwd=ROOT, timeout=30,
        )
        return (Path(out_dir) / "entry.txt").read_text(encoding="utf-8")

    def test_entry_exact_and_within_limit(self):
        with tempfile.TemporaryDirectory() as d:
            text = self.run_main(d)
        self.assertEqual(text, EXPECTED + "\n")
        self.assertTrue(1 <= len(text.strip()) <= 140)
        self.assertEqual(len(text.strip()), 127)

    def test_single_line_format(self):
        with tempfile.TemporaryDirectory() as d:
            text = self.run_main(d)
        self.assertEqual(text.count("\n"), 1)
        self.assertNotIn("\r", text)
        self.assertTrue(text.strip().endswith("Starting now."))

    def test_deterministic_and_creates_output_dir(self):
        with tempfile.TemporaryDirectory() as d:
            nested = Path(d) / "deep" / "out"
            first = self.run_main(nested)
            second = self.run_main(nested)
        self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
