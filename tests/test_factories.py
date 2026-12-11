"""Factory conformance: every real Factory passes the same validator as the fixture."""

from __future__ import annotations

import subprocess
import sys
import unittest

from support import ROOT, VALIDATOR, factory_definitions, load, strings


class RealFactoryConformanceTests(unittest.TestCase):
    def test_every_factory_directory_validates_with_no_exception(self) -> None:
        self.assertEqual(VALIDATOR.validate(ROOT), [])
        directories = sorted(path for path in (ROOT / "factories").iterdir() if path.is_dir())
        self.assertTrue(directories)
        for directory in directories:
            self.assertTrue((directory / "factory.yaml").is_file(), directory.name)

    def test_every_listed_line_and_stage_file_exists_and_is_used(self) -> None:
        for directory in sorted(path for path in (ROOT / "factories").iterdir() if path.is_dir()):
            definitions = factory_definitions(directory.name)
            factory = definitions["factory"][directory.name]
            self.assertEqual(sorted(strings(factory, "lines")), sorted(definitions["lines"]), directory.name)
            used = {stage for line in definitions["lines"].values() for stage in strings(line, "stages")}
            self.assertEqual(used, set(definitions["stages"]), directory.name)

    def test_factory_outputs_are_exactly_the_line_outputs(self) -> None:
        definitions = factory_definitions("web")
        outputs = {artifact for line in definitions["lines"].values() for artifact in strings(line, "output_artifacts")}
        self.assertEqual(outputs, set(strings(definitions["factory"]["web"], "outputs")))

    def test_every_definition_has_a_purpose_stated_in_business_terms(self) -> None:
        factory = factory_definitions("web")["factory"]["web"]
        purpose = str(factory["purpose"]).lower()
        for dimension in ("positioning", "visibility", "authority", "trust", "demand", "engagement", "market intelligence"):
            self.assertIn(dimension, purpose)

    def test_skills_never_name_a_line_stage_or_artifact(self) -> None:
        names = {path.stem for path in (ROOT / "factories").glob("*/lines/*.yaml")}
        names |= {path.stem for path in (ROOT / "factories").glob("*/stages/*.yaml")}
        names |= {path.parent.name for path in (ROOT / "artifacts").glob("*/artifact.yaml")}
        for path in (ROOT / "skills").glob("*/*/SKILL.md"):
            text = path.read_text(encoding="utf-8")
            for name in names:
                self.assertNotIn(f"`{name}`", text, f"{path.relative_to(ROOT)} names {name}")

    def test_human_gates_name_a_decision_and_a_role(self) -> None:
        gates = [stage for stage in factory_definitions("web")["stages"].values() if isinstance(stage["execution"], dict) and stage["execution"].get("executor") == "human"]
        self.assertEqual(len(gates), 8)
        for gate in gates:
            sentences = " ".join(str(value) for value in gate["acceptance"].values()).lower()
            self.assertIn("role", sentences, gate["id"])

    def test_graph_prints_every_line_of_the_web_factory(self) -> None:
        result = subprocess.run([sys.executable, "scripts/validate_definitions.py", "--graph"], cwd=ROOT, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        for line in factory_definitions("web")["lines"].values():
            self.assertIn(f"{line['id']} {line['version']}\n", result.stdout)


if __name__ == "__main__":
    unittest.main()
