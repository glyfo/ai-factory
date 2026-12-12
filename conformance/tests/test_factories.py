"""Factory conformance: every real Factory passes the same validator as the fixture."""

from __future__ import annotations

import re
import subprocess
import sys
import unittest

from support import ROOT, VALIDATOR, factory_definitions, load, strings


def factory_ids() -> list[str]:
    return sorted(path.name for path in (ROOT / "reference" / "factories").iterdir() if path.is_dir())


def headings(text: str) -> list[str]:
    return re.findall(r"^## (\d+\. .+)$", text, re.M)


class RealFactoryConformanceTests(unittest.TestCase):
    def test_every_factory_directory_validates_with_no_exception(self) -> None:
        self.assertEqual(VALIDATOR.validate(ROOT), [])
        directories = sorted(path for path in (ROOT / "reference" / "factories").iterdir() if path.is_dir())
        self.assertTrue(directories)
        for directory in directories:
            self.assertTrue((directory / "factory.yaml").is_file(), directory.name)

    def test_every_listed_line_and_stage_file_exists_and_is_used(self) -> None:
        for directory in sorted(path for path in (ROOT / "reference" / "factories").iterdir() if path.is_dir()):
            definitions = factory_definitions(directory.name)
            factory = definitions["factory"][directory.name]
            self.assertEqual(sorted(strings(factory, "lines")), sorted(definitions["lines"]), directory.name)
            used = {stage for line in definitions["lines"].values() for stage in strings(line, "stages")}
            self.assertEqual(used, set(definitions["stages"]), directory.name)

    def test_factory_outputs_are_exactly_the_line_outputs(self) -> None:
        for factory in factory_ids():
            definitions = factory_definitions(factory)
            outputs = {artifact for line in definitions["lines"].values() for artifact in strings(line, "output_artifacts")}
            self.assertEqual(outputs, set(strings(definitions["factory"][factory], "outputs")), factory)

    def test_every_purpose_is_one_sentence_that_states_what_the_factory_is_for(self) -> None:
        for factory in factory_ids():
            purpose = str(factory_definitions(factory)["factory"][factory]["purpose"])
            self.assertGreaterEqual(len(purpose.split()), 12, f"{factory}: the purpose is too short to state a business value")
            self.assertTrue(purpose.rstrip().endswith("."), factory)

    def test_declared_entry_fields_agree_with_the_required_fields(self) -> None:
        declared = 0
        for path in sorted((ROOT / "reference" / "artifacts").glob("*/artifact.yaml")):
            contract = load(path)["contract"]
            entries = contract.get("entry_fields")
            if entries is None:
                continue
            declared += 1
            self.assertIsInstance(entries, dict, path.parent.name)
            for field, names in entries.items():
                self.assertIn(field, strings(contract, "required_fields"), f"{path.parent.name}: {field} is not a required field")
                self.assertIsInstance(names, list, f"{path.parent.name}.{field}")
                self.assertTrue(names and all(isinstance(name, str) and name for name in names), f"{path.parent.name}.{field}")
                self.assertEqual(len(names), len(set(names)), f"{path.parent.name}.{field} repeats a field")
        self.assertGreater(declared, 0)

    def test_skills_never_name_a_line_stage_or_artifact(self) -> None:
        names = {path.stem for path in (ROOT / "reference" / "factories").glob("*/lines/*.yaml")}
        names |= {path.stem for path in (ROOT / "reference" / "factories").glob("*/stages/*.yaml")}
        names |= {path.parent.name for path in (ROOT / "reference" / "artifacts").glob("*/artifact.yaml")}
        for path in (ROOT / "reference" / "skills").glob("*/*/SKILL.md"):
            text = path.read_text(encoding="utf-8")
            for name in names:
                self.assertNotIn(f"`{name}`", text, f"{path.relative_to(ROOT)} names {name}")

    def test_human_gates_name_a_decision_and_a_role(self) -> None:
        gates = [
            stage
            for factory in factory_ids()
            for stage in factory_definitions(factory)["stages"].values()
            if isinstance(stage["execution"], dict) and stage["execution"].get("executor") == "human"
        ]
        self.assertTrue(gates)
        for gate in gates:
            sentences = " ".join(str(value) for value in gate["acceptance"].values()).lower()
            self.assertIn("role", sentences, gate["id"])

    def test_graph_prints_every_line_of_every_factory(self) -> None:
        result = subprocess.run([sys.executable, "conformance/validate_definitions.py", "--graph"], cwd=ROOT, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        for factory in factory_ids():
            for line in factory_definitions(factory)["lines"].values():
                self.assertIn(f"{line['id']} {line['version']}\n", result.stdout)


class UseCaseCompletenessTests(unittest.TestCase):
    """A Factory is a use case only when all of its parts exist. Add a Factory and these tests name what is missing."""

    def test_every_factory_has_its_document_graph_and_scenarios(self) -> None:
        for factory in factory_ids():
            self.assertTrue((ROOT / f"reference/use-cases/{factory}.md").is_file(), f"{factory}: reference/use-cases/{factory}.md is missing")
            self.assertTrue((ROOT / f"reference/use-cases/{factory}/graph.md").is_file(), f"{factory}: graph.md is missing")
            self.assertTrue(list((ROOT / f"reference/use-cases/{factory}/scenarios").glob("*.yaml")), f"{factory}: no scenarios")

    def test_every_use_case_document_follows_the_template(self) -> None:
        template = headings((ROOT / "reference/use-cases/TEMPLATE.md").read_text(encoding="utf-8"))
        self.assertEqual(len(template), 11)
        for factory in factory_ids():
            document = (ROOT / f"reference/use-cases/{factory}.md").read_text(encoding="utf-8")
            self.assertEqual(headings(document), template, factory)
            self.assertIn(f"<!-- generated:usecase-{factory} -->", document, factory)
            self.assertRegex(document, r"(?m)^Status: ", factory)

    def test_every_factory_is_listed_in_the_reference_use_case_table(self) -> None:
        readme = (ROOT / "reference/README.md").read_text(encoding="utf-8")
        table = readme.split("## Use cases", 1)[1].split("The [use case standard]", 1)[0]
        for factory in factory_ids():
            self.assertIn(f"(`{factory}`)", table, factory)
            self.assertIn(f"use-cases/{factory}.md", table, factory)

    def test_no_candidate_is_also_a_complete_factory(self) -> None:
        candidates = (ROOT / "reference/use-cases/candidates.md").read_text(encoding="utf-8")
        for factory in factory_ids():
            self.assertIsNone(re.search(rf"^\| \d+ \| {factory.title()} \|", candidates, re.M), f"{factory} is complete and still a candidate")

    def test_scenarios_have_no_other_files_and_use_a_known_class(self) -> None:
        for factory in factory_ids():
            files = sorted((ROOT / f"reference/use-cases/{factory}/scenarios").iterdir())
            self.assertTrue(all(path.suffix == ".yaml" for path in files), factory)
            for path in files:
                self.assertTrue(re.fullmatch(r"[A-Z]+-\d{2}\.yaml", path.name), path.name)
                self.assertEqual(load(path)["id"], path.stem)


if __name__ == "__main__":
    unittest.main()
