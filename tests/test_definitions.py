from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]


class DefinitionValidationTests(unittest.TestCase):
    def test_media_factory_definitions_are_connected(self) -> None:
        result = subprocess.run(
            [sys.executable, "scripts/validate_definitions.py"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Definition validation passed.", result.stdout)


if __name__ == "__main__":
    unittest.main()
