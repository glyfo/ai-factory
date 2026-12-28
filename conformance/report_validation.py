#!/usr/bin/env python3
"""Report architecture metrics and test results from the repository.

Usage:
  report_validation.py           print the generated blocks
  report_validation.py --run     also execute the test groups and print their results
  report_validation.py --write   rewrite the generated blocks in the documents (executes the test groups)

The script only reads definitions and runs the repository tests. It adds no dependency.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
_SPEC = importlib.util.spec_from_file_location("definition_validator_report", ROOT / "conformance" / "validate_definitions.py")
assert _SPEC and _SPEC.loader
VALIDATOR = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(VALIDATOR)

REPORT = ROOT / "conformance" / "validation-report.md"

# Validation levels, in the order of conformance/validation-levels.md, with the tests that exercise them.
LEVELS = (
    ("Specification conformance", ("conformance/tests/test_definitions.py", "conformance/tests/test_packages.py", "conformance/tests/test_records.py"), ("test_definitions.py", "test_packages.py", "test_records.py")),
    ("Factory conformance", (), None),
    ("Scenario representability", (), None),
    ("Runtime integration", (), None),
    ("Business outcome evaluation", (), None),
)
CONSISTENCY = ("conformance/tests/test_documentation.py",)


def _load(path: Path) -> dict[str, object]:
    return VALIDATOR.parse_yaml(path.read_text(encoding="utf-8"))


def _strings(definition: dict[str, object], field: str) -> list[str]:
    return VALIDATOR.strings(definition, field)


def defined_tests(files: tuple[str, ...]) -> int:
    return sum(len(re.findall(r"^    def test_", (ROOT / name).read_text(encoding="utf-8"), re.M)) for name in files)


def table_rows(text: str, heading: str) -> int:
    """Count the body rows of the first table after a heading."""
    rows: list[str] = []
    started = False
    for line in text.split(heading, 1)[1].splitlines():
        if line.startswith("|"):
            started = True
            rows.append(line)
        elif started:
            break
    return max(len(rows) - 2, 0)


def architecture_metrics() -> list[tuple[str, int, str]]:
    specification = (ROOT / "spec/specification.md").read_text(encoding="utf-8")
    fixture = ROOT / "conformance/tests/fixtures/example"
    return [
        ("Core entities", table_rows(specification, "### Entities"), "spec/specification.md, Entities"),
        ("Validator rules", table_rows(specification, "## 6. Validation rules"), "spec/specification.md section 6"),
        ("Validation levels", table_rows((ROOT / "conformance/validation-levels.md").read_text(encoding="utf-8"), "Their names and order are the same in every document."), "conformance/validation-levels.md"),
        ("Definition schemas", len(list((ROOT / "spec" / "schemas").glob("*.schema.json"))), "spec/schemas/"),
        ("Conformance fixture Stages", len(list(fixture.glob("reference/factories/*/stages/*.yaml"))), "conformance/tests/fixtures/example/"),
    ]


def render_architecture() -> str:
    rows = ["| Metric | Value | Source |", "| --- | --- | --- |"]
    rows += [f"| {name} | {value} | {source} |" for name, value, source in architecture_metrics()]
    return "\n".join(rows)


def render_tests() -> str:
    rows = ["| Validation level | Tests defined | Tests |", "| --- | --- | --- |"]
    for level, files, _ in LEVELS:
        rows.append(f"| {level} | {defined_tests(files)} | {', '.join(f'`{f}`' for f in files) or 'none in this repository'} |")
    rows.append(f"| Consistency checks (not a validation level) | {defined_tests(CONSISTENCY)} | {', '.join(f'`{f}`' for f in CONSISTENCY)} |")
    return "\n".join(rows)


def run_group(pattern: str) -> tuple[int, bool]:
    result = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "conformance/tests", "-p", pattern], cwd=ROOT, capture_output=True, text=True, check=False)
    ran = re.search(r"^Ran (\d+) tests?", result.stderr, re.M)
    return (int(ran.group(1)) if ran else 0), result.returncode == 0


def render_executed() -> str:
    rows = ["| Validation level | Tests run | Result |", "| --- | --- | --- |"]
    for level, _, pattern in LEVELS:
        if pattern is None:
            rows.append(f"| {level} | 0 | not executed: needs a Factory, a runtime or observed results |")
            continue
        ran, ok = 0, True
        for single in (pattern,) if isinstance(pattern, str) else pattern:
            count, passed = run_group(single)
            ran, ok = ran + count, ok and passed
        rows.append(f"| {level} | {ran} | {'passed' if ok else 'FAILED'} |")
    return "\n".join(rows)


def block(name: str, body: str) -> str:
    return f"<!-- generated:{name} -->\n{body}\n<!-- /generated:{name} -->"


def replace_block(text: str, name: str, body: str) -> str:
    pattern = re.compile(rf"<!-- generated:{re.escape(name)} -->\n(?:.*?\n)?<!-- /generated:{re.escape(name)} -->", re.S)
    if not pattern.search(text):
        raise SystemExit(f"missing generated block '{name}': add the markers <!-- generated:{name} --> and <!-- /generated:{name} --> where it belongs")
    return pattern.sub(lambda _: block(name, body), text)


def generated_blocks(execute: bool) -> dict[Path, dict[str, str]]:
    blocks: dict[Path, dict[str, str]] = {REPORT: {"architecture": render_architecture(), "tests": render_tests()}}
    if execute:
        blocks[REPORT]["executed"] = render_executed()
    return blocks


def main(argv: list[str] | None = None) -> int:
    arguments = sys.argv[1:] if argv is None else argv
    write = "--write" in arguments
    blocks = generated_blocks(execute=write or "--run" in arguments)
    if write:
        for path, named in blocks.items():
            text = path.read_text(encoding="utf-8")
            for name, body in named.items():
                text = replace_block(text, name, body)
            path.write_text(text, encoding="utf-8")
        print("Updated generated blocks.")
        return 0
    for path, named in blocks.items():
        for name, body in named.items():
            print(f"[{path.relative_to(ROOT)}] {name}\n{body}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
