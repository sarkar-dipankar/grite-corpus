import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class FigureTests(unittest.TestCase):
    def test_missing_raw_csv(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, str(Path(__file__).with_name("plot_coordination.py")),
                 "--raw", directory],
                capture_output=True, text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(len(result.stderr.splitlines()), 1)
            self.assertIn("coordination.csv", result.stderr)
            self.assertIn("make raw GRITE=", result.stderr)
