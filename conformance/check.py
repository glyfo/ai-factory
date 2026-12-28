#!/usr/bin/env python3
"""Run every check of the repository with one command and one exit code.

  python3 conformance/check.py

Steps: validate the definitions, validate each Factory of the repository if it holds any, run the whole test suite (specification tests and the consistency checks on the documents), then print the results by
validation level. Fix the first failing step before the next one.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]

DEFINED = ROOT / "reference" / "factories"
FACTORIES = sorted(path.name for path in DEFINED.iterdir() if path.is_dir()) if DEFINED.is_dir() else []

STEPS = (
    ("Definitions", [sys.executable, "conformance/validate_definitions.py"]),
    *((f"Factory {factory} on its own", [sys.executable, "conformance/validate_definitions.py", "--factory", factory]) for factory in FACTORIES),
    ("Tests", [sys.executable, "-m", "unittest", "discover", "-s", "conformance/tests"]),
)


def main() -> int:
    for name, command in STEPS:
        result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=False)
        if result.returncode != 0:
            print(f"FAILED  {name}\n")
            print((result.stdout + result.stderr).rstrip())
            return 1
        last = (result.stdout + result.stderr).strip().splitlines()[-1]
        print(f"passed  {name}: {last}")
    spec = importlib.util.spec_from_file_location("report_validation", ROOT / "conformance" / "report_validation.py")
    assert spec and spec.loader
    report = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(report)
    print("\nResults by validation level")
    print(report.render_executed())
    print("\nAll checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
