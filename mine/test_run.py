import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class LogHeaderTests(unittest.TestCase):
    def run_miner(self, text):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "events.csv"
            path.write_text(text, encoding="utf-8")
            out = path.parent / "figures"
            result = subprocess.run(
                [sys.executable, str(Path(__file__).with_name("run.py")),
                 "--log", str(path), "--out", str(out)],
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertFalse(out.exists())
            self.assertNotIn("Traceback", result.stderr)
            self.assertIn(str(path), result.stderr)
            self.assertIn("data/SCHEMA.md", result.stderr)
            return result.stderr

    def test_missing_flags(self):
        error = self.run_miner(
            "run_id,kind,actor,lock_outcome\nno-coord,issue_updated,01,none\n"
        )
        self.assertIn("missing required columns: conflict, duplicate", error)

    def test_empty_file(self):
        error = self.run_miner("")
        self.assertIn("actor, conflict, duplicate, kind, lock_outcome, run_id", error)
