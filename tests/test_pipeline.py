
import subprocess
import sys
import unittest
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[1]

SCRIPT = PROJECT_DIR / "scripts" / "cleaning_pipeline.py"
MALFORMED_FILE = PROJECT_DIR / "tests" / "fixtures" / "malformed.csv"


class TestMalformedInput(unittest.TestCase):

    def test_malformed_input_fails_with_clear_error(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), str(MALFORMED_FILE)],
            cwd=PROJECT_DIR,
            capture_output=True,
            text=True
        )

        output = result.stdout + result.stderr

        self.assertNotEqual(result.returncode, 0)
        self.assertIn(
            "Malformed input: missing required columns",
            output
        )


if __name__ == "__main__":
    unittest.main()
