from __future__ import annotations

import importlib.util
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
FIXTURE = ROOT / "conformance" / "tests" / "fixtures" / "example"
SPEC = importlib.util.spec_from_file_location("definition_validator", ROOT / "conformance" / "validate_definitions.py")
assert SPEC and SPEC.loader
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)

COMPOSITION = ROOT / "conformance" / "tests" / "fixtures" / "composition"
STAGES = "reference/factories/example/stages"
LINE = "reference/factories/example/lines/document-to-package.yaml"


class DefinitionValidationTests(unittest.TestCase):
    def copy_repository(self) -> tuple[tempfile.TemporaryDirectory[str], Path]:
        """Copy the repository and overlay the conformance fixture on it."""
        temporary_directory = tempfile.TemporaryDirectory()
        destination = Path(temporary_directory.name) / "ai-factory"
        skipped = {".git", ".venv", "__pycache__", "fixtures"}
        definitions = {"factories", "skills", "artifacts"}

        def ignore(directory: str, names: list[str]) -> set[str]:
            return {name for name in names if name in skipped or (Path(directory) == ROOT / "reference" and name in definitions)}

        shutil.copytree(ROOT, destination, ignore=ignore)
        shutil.copytree(FIXTURE, destination, dirs_exist_ok=True)
        return temporary_directory, destination

    def mutate(self, relative_path: str, old: str, new: str) -> list[str]:
        temporary_directory, repository = self.copy_repository()
        self.addCleanup(temporary_directory.cleanup)
        path = repository / relative_path
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")
        return VALIDATOR.validate(repository)

    def append(self, relative_path: str, extra: str) -> list[str]:
        temporary_directory, repository = self.copy_repository()
        self.addCleanup(temporary_directory.cleanup)
        path = repository / relative_path
        path.write_text(path.read_text(encoding="utf-8") + extra, encoding="utf-8")
        return VALIDATOR.validate(repository)

    def graph(self) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "conformance/validate_definitions.py", "--root", str(FIXTURE), "--graph"],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )

    def test_the_repository_validates(self) -> None:
        result = subprocess.run([sys.executable, "conformance/validate_definitions.py"], cwd=ROOT, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Definition validation passed.", result.stdout)

    def test_fixture_validates(self) -> None:
        self.assertEqual(VALIDATOR.validate(FIXTURE), [])
        temporary_directory, repository = self.copy_repository()
        self.addCleanup(temporary_directory.cleanup)
        self.assertEqual(VALIDATOR.validate(repository), [])

    def test_fixture_line_declares_its_inputs_outputs_and_stages(self) -> None:
        line = VALIDATOR.parse_yaml((FIXTURE / LINE).read_text(encoding="utf-8"))
        self.assertEqual(line["input_artifacts"], ["source-document", "style-guide"])
        self.assertEqual(line["output_artifacts"], ["package"])
        self.assertEqual(line["stages"], ["brief.extract", "plan.design", "plan.review", "package.build"])

    def test_validator_rejects_an_unknown_stage_in_a_line(self) -> None:
        errors = self.mutate(LINE, "  - brief.extract\n", "  - brief.extract\n  - missing.stage\n")
        self.assertIn("Line 'document-to-package': unknown Stage 'missing.stage'", errors)

    def test_validator_rejects_a_stage_cycle(self) -> None:
        errors = self.mutate(f"{STAGES}/brief.extract.yaml", "  - source-document\n", "  - source-document\n  - plan\n")
        self.assertIn("Line 'document-to-package': Stage dependencies contain a cycle", errors)

    def test_validator_rejects_a_stage_input_without_an_upstream_producer(self) -> None:
        errors = self.mutate(LINE, "  - source-document\n", "")
        self.assertIn(
            "Line 'document-to-package': Stage 'brief.extract' input Artifact 'source-document' has no Line input or upstream producer",
            errors,
        )

    def test_validator_rejects_an_input_with_two_providers(self) -> None:
        errors = self.mutate(f"{STAGES}/plan.review.yaml", "output_artifacts:\n  - approved-plan\n", "output_artifacts:\n  - approved-plan\n  - brief\n")
        self.assertIn("Line 'document-to-package': Stage 'plan.design' input Artifact 'brief' has more than one provider", errors)

    def test_validator_rejects_an_unconsumed_line_input(self) -> None:
        errors = self.mutate(LINE, "  - style-guide\n", "  - style-guide\n  - package\n")
        self.assertIn("Line 'document-to-package': input 'package' is not consumed", errors)

    def test_validator_rejects_a_line_output_no_stage_produces(self) -> None:
        errors = self.mutate(LINE, "output_artifacts:\n  - package\n", "output_artifacts:\n  - package\n  - plan\n  - brief\n  - approved-plan\n  - source-document\n")
        self.assertIn("Line 'document-to-package': no Stage produces output Artifact 'source-document'", errors)

    def test_validator_rejects_a_factory_output_no_line_produces(self) -> None:
        errors = self.mutate("reference/factories/example/factory.yaml", "outputs:\n", "outputs:\n  - brief\n")
        self.assertIn("Factory 'example': no Line produces output 'brief'", errors)

    def test_validator_rejects_an_undeclared_line_output(self) -> None:
        errors = self.mutate("reference/factories/example/factory.yaml", "outputs:\n  - package\n", "outputs:\n  - brief\n")
        self.assertIn("Factory 'example': Line 'document-to-package' produces undeclared Artifact 'package'", errors)

    def test_validator_rejects_a_stage_no_line_uses(self) -> None:
        temporary_directory, repository = self.copy_repository()
        self.addCleanup(temporary_directory.cleanup)
        source = repository / f"{STAGES}/brief.extract.yaml"
        (repository / f"{STAGES}/orphan.extract.yaml").write_text(source.read_text(encoding="utf-8").replace("id: brief.extract", "id: orphan.extract"), encoding="utf-8")
        self.assertIn("Stage 'orphan.extract': not used by any Line", VALIDATOR.validate(repository))

    def test_validator_rejects_a_skill_that_shares_a_stage_id(self) -> None:
        errors = self.mutate("reference/skills/outline.structure/skill.yaml", "id: outline.structure", "id: package.build")
        self.assertIn("Skill 'package.build': id collides with Stage 'package.build'", errors)

    def test_validator_rejects_removed_stage_fields(self) -> None:
        for field in ("depends_on", "inputs", "outputs", "when"):
            errors = self.append(f"{STAGES}/brief.extract.yaml", f"\n{field}:\n  - something\n")
            self.assertIn(f"reference/factories/example/stages/brief.extract.yaml: unsupported field '{field}'", errors)

    def test_validator_rejects_an_executor_that_conflicts_with_deterministic_mode(self) -> None:
        errors = self.mutate(f"{STAGES}/package.build.yaml", "executor: logic", "executor: agent")
        self.assertIn("Stage 'package.build': deterministic mode requires executor 'logic'", errors)

    def test_validator_rejects_a_line_its_factory_does_not_list(self) -> None:
        temporary_directory, repository = self.copy_repository()
        self.addCleanup(temporary_directory.cleanup)
        source = repository / LINE
        (repository / "reference/factories/example/lines/unlisted.yaml").write_text(source.read_text(encoding="utf-8").replace("id: document-to-package", "id: unlisted"), encoding="utf-8")
        self.assertIn("Line 'unlisted': not listed by Factory 'example'", VALIDATOR.validate(repository))

    def test_validator_rejects_a_stage_outside_a_factory_directory(self) -> None:
        temporary_directory, repository = self.copy_repository()
        self.addCleanup(temporary_directory.cleanup)
        (repository / "reference/factories/stray/stages").mkdir(parents=True)
        source = repository / f"{STAGES}/brief.extract.yaml"
        (repository / "reference/factories/stray/stages/stray.step.yaml").write_text(source.read_text(encoding="utf-8").replace("id: brief.extract", "id: stray.step"), encoding="utf-8")
        self.assertTrue(any("Stage 'stray.step': reference/factories/stray/stages/stray.step.yaml is not inside a Factory directory" in error for error in VALIDATOR.validate(repository)))

    def test_validator_rejects_a_skill_no_stage_uses_and_accepts_an_artifact_no_stage_uses(self) -> None:
        temporary_directory, repository = self.copy_repository()
        self.addCleanup(temporary_directory.cleanup)
        (repository / "reference/skills/unused").mkdir()
        (repository / "reference/skills/unused/skill.yaml").write_text("id: unused.skill\nversion: 1.0.0\ndescription: Unused.\nimplementation:\n  type: instructional\n  entrypoint: SKILL.md\n", encoding="utf-8")
        (repository / "reference/skills/unused/SKILL.md").write_text("# Unused\n", encoding="utf-8")
        (repository / "reference/artifacts/unused").mkdir()
        (repository / "reference/artifacts/unused/artifact.yaml").write_text("id: unused-artifact\nversion: 1.0.0\ndescription: Unused.\nformat: json\ncontract:\n  required_fields:\n    - field\n", encoding="utf-8")
        errors = VALIDATOR.validate(repository)
        self.assertIn("Skill 'unused.skill': not used by any Stage", errors)
        self.assertEqual([error for error in errors if "unused-artifact" in error], [])

    def test_validator_rejects_a_definition_without_a_name_or_with_a_name_that_is_too_long(self) -> None:
        cases = [
            (f"{STAGES}/plan.review.yaml", "name: Review plan\n"),
            (LINE, "name: Document to package\n"),
        ]
        for path, line in cases:
            errors = self.mutate(path, line, "")
            self.assertTrue(any("missing required field 'name'" in error for error in errors), (path, errors))
        errors = self.mutate(LINE, "description: Turn a source document into a reviewed package.\n", "")
        self.assertTrue(any("missing required field 'description'" in error for error in errors), errors)
        errors = self.mutate(f"{STAGES}/plan.review.yaml", "name: Review plan", "name: " + "x" * 81)
        self.assertTrue(any("at most 80" in error for error in errors), errors)
        for path in (ROOT / "conformance/tests/fixtures/example/reference/skills").rglob("skill.yaml"):
            relative = str(path.relative_to(FIXTURE))
            self.assertTrue(any("missing required field 'name'" in error for error in self.mutate(relative, re.search(r"name: .*\n", path.read_text(encoding="utf-8")).group(0), "")), relative)
            break
        for path in (ROOT / "conformance/tests/fixtures/example/reference/artifacts").rglob("artifact.yaml"):
            relative = str(path.relative_to(FIXTURE))
            self.assertTrue(any("missing required field 'name'" in error for error in self.mutate(relative, re.search(r"name: .*\n", path.read_text(encoding="utf-8")).group(0), "")), relative)
            break

    def test_validator_rejects_a_duplicate_id(self) -> None:
        temporary_directory, repository = self.copy_repository()
        self.addCleanup(temporary_directory.cleanup)
        source = repository / "reference/artifacts/plan/artifact.yaml"
        (repository / "reference/artifacts/plan-copy").mkdir()
        (repository / "reference/artifacts/plan-copy/artifact.yaml").write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
        self.assertTrue(any("duplicate ID 'plan'" in error for error in VALIDATOR.validate(repository)))

    def test_validator_rejects_an_id_that_breaks_its_pattern(self) -> None:
        errors = self.mutate("reference/artifacts/plan/artifact.yaml", "id: plan", "id: Plan_One")
        self.assertTrue(any("does not match required pattern" in error for error in errors))

    def test_validator_rejects_an_invalid_version(self) -> None:
        errors = self.mutate(f"{STAGES}/brief.extract.yaml", "version: 1.0.0", "version: one")
        self.assertTrue(any("does not match required pattern" in error for error in errors))

    def test_validator_rejects_a_line_that_receives_and_produces_one_artifact_type(self) -> None:
        errors = self.mutate(LINE, "  - style-guide\n", "  - style-guide\n  - brief\n")
        self.assertIn("Line 'document-to-package': Stage 'plan.design' input Artifact 'brief' has more than one provider", errors)

    def test_validator_rejects_a_skill_that_declares_artifacts_or_acceptance(self) -> None:
        errors = self.append("reference/skills/outline.structure/skill.yaml", "input_artifacts:\n  - brief\nacceptance:\n  done: Done.\n")
        self.assertIn("reference/skills/outline.structure/skill.yaml: unsupported field 'input_artifacts'", errors)
        self.assertIn("reference/skills/outline.structure/skill.yaml: unsupported field 'acceptance'", errors)

    def test_validator_rejects_an_artifact_without_a_contract(self) -> None:
        errors = self.mutate("reference/artifacts/plan/artifact.yaml", "contract:\n  required_fields:\n    - content\n", "")
        self.assertTrue(any("missing required field 'contract'" in error for error in errors))

    def test_validator_accepts_a_state_and_a_fact_with_a_subject(self) -> None:
        for kind in ("state", "fact"):
            errors = self.mutate("reference/artifacts/plan/artifact.yaml", "contract:\n", f"kind: {kind}\nsubject: content\ncontract:\n")
            self.assertEqual([], errors)

    def test_validator_rejects_a_kind_or_subject_that_does_not_hold(self) -> None:
        for added in ("kind: state\n", "subject: content\n", "kind: state\nsubject: nothing\n", "kind: event\nsubject: content\n"):
            errors = self.mutate("reference/artifacts/plan/artifact.yaml", "contract:\n", added + "contract:\n")
            self.assertTrue(errors, added)

    def test_validator_rejects_an_unknown_executor(self) -> None:
        errors = self.mutate(f"{STAGES}/plan.review.yaml", "executor: human", "executor: robot")
        self.assertTrue(any("unsupported value 'robot'" in error for error in errors))

    def test_validator_rejects_an_invalid_acceptance_mapping(self) -> None:
        errors = self.mutate(f"{STAGES}/plan.review.yaml", "  decision-recorded:", "  Decision-Recorded:")
        self.assertTrue(any("does not match required pattern" in error for error in errors))
        errors = self.mutate(f"{STAGES}/plan.review.yaml", "acceptance:\n  decision-recorded: The decision on the plan is recorded with the reviewing role.\n", "acceptance:\n")
        self.assertTrue(any("acceptance" in error for error in errors))

    def test_validator_rejects_a_missing_stage_objective(self) -> None:
        errors = self.mutate(f"{STAGES}/brief.extract.yaml", "objective: Extract the key points of a source document into a brief.\n", "")
        self.assertTrue(any("missing required field 'objective'" in error for error in errors))

    def test_validator_rejects_a_missing_skill_entrypoint(self) -> None:
        temporary_directory, repository = self.copy_repository()
        self.addCleanup(temporary_directory.cleanup)
        (repository / "reference/skills/text.extract/SKILL.md").unlink()
        self.assertTrue(any("missing implementation entrypoint 'SKILL.md'" in error for error in VALIDATOR.validate(repository)))

    def test_validator_rejects_a_version_that_disagrees_across_files(self) -> None:
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        errors = self.mutate("README.md", f"Version {version}.", "Version 0.0.1.")
        self.assertTrue(any(error.startswith("README.md: states a different version") for error in errors))
        errors = self.mutate("CHANGELOG.md", f"## {version}", "## 0.0.1")
        self.assertTrue(any(error.startswith("CHANGELOG.md: newest entry") for error in errors))
        errors = self.mutate("spec/specification.md", f"Version: {version}", "Version: 0.0.1")
        self.assertTrue(any(error.startswith("spec/specification.md: states a different version") for error in errors))

    def test_operations_examples_conform_to_their_schemas(self) -> None:
        text = (ROOT / "spec/operations.md").read_text(encoding="utf-8")
        recognise = {
            "artifact-instance": lambda record: "type_version" in record,
            "evidence": lambda record: "kind" in record,
            "run": lambda record: "line_version" in record,
            "stage-execution": lambda record: "stage_version" in record,
            "attempt": lambda record: "executors" in record,
        }
        checked = []
        records = [VALIDATOR.parse_yaml(block) for block in re.findall(r"```yaml\n(.*?)```", text, re.S)]
        records += [__import__("json").loads(block) for block in re.findall(r"```json\n(.*?)```", text, re.S)]
        for record in records:
            for name, matches in recognise.items():
                if matches(record):
                    schema = __import__("json").loads((ROOT / f"spec/schemas/{name}.schema.json").read_text(encoding="utf-8"))
                    errors: list[str] = []
                    VALIDATOR.validate_value(record, schema, name, errors)
                    self.assertEqual(errors, [], name)
                    checked.append(name)
        self.assertEqual(sorted(set(checked)), ["artifact-instance", "attempt", "evidence", "run", "stage-execution"])

    def test_a_factory_validates_on_its_own_with_the_definitions_it_uses(self) -> None:
        for factory in ("supplier", "consumer"):
            self.assertEqual(VALIDATOR.validate(COMPOSITION, factory=factory), [], factory)
        self.assertEqual(VALIDATOR.validate(FIXTURE, factory="example"), [])

    def test_a_broken_factory_does_not_stop_another_factory_from_validating(self) -> None:
        temporary_directory, repository = self.copy_repository()
        self.addCleanup(temporary_directory.cleanup)
        shutil.copytree(COMPOSITION / "reference", repository / "reference", dirs_exist_ok=True)
        path = repository / "reference/factories/consumer/stages/plan.write.yaml"
        path.write_text(path.read_text(encoding="utf-8").replace("objective:", "goal:", 1), encoding="utf-8")
        self.assertEqual(VALIDATOR.validate(repository, factory="supplier"), [])
        self.assertTrue(VALIDATOR.validate(repository, factory="consumer"))
        self.assertTrue(VALIDATOR.validate(repository))

    def test_an_unknown_factory_is_reported(self) -> None:
        self.assertEqual(VALIDATOR.validate(ROOT, factory="nope"), ["Factory 'nope': not found"])

    def test_the_graph_can_be_limited_to_one_factory(self) -> None:
        result = subprocess.run([sys.executable, "conformance/validate_definitions.py", "--root", str(COMPOSITION), "--factory", "supplier", "--graph"], cwd=ROOT, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("request-to-brief 1.0.0", result.stdout)
        self.assertNotIn("brief-to-plan", result.stdout)

    def test_the_consumers_report_names_the_owner_the_producers_and_the_consumers(self) -> None:
        def report(artifact: str) -> subprocess.CompletedProcess[str]:
            return subprocess.run([sys.executable, "conformance/validate_definitions.py", "--root", str(COMPOSITION), "--consumers", artifact], cwd=ROOT, capture_output=True, text=True, check=False)

        produced = report("brief")
        self.assertEqual(produced.returncode, 0, produced.stderr)
        self.assertIn("owner: supplier (the Factory that produces it)", produced.stdout)
        self.assertIn("produced by: supplier brief.write", produced.stdout)
        self.assertIn("consumer plan.write", produced.stdout)
        self.assertIn("owner: consumer (the only Factory that consumes it)", report("style-guide").stdout)
        self.assertEqual(report("no-such-artifact").returncode, 1)

    def test_the_owner_is_undecided_when_several_factories_consume_an_artifact_and_none_produces_it(self) -> None:
        lines = VALIDATOR.consumers_report(COMPOSITION, "policy")
        self.assertIn("  owner: undecided (several Factories consume it and none produces it)", lines)

    def test_graph_prints_the_inferred_production_graph(self) -> None:
        result = self.graph()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("  package.build  <- brief.extract, plan.review\n", result.stdout)

    def test_specification_examples_match_the_fixture(self) -> None:
        specification = (ROOT / "spec/specification.md").read_text(encoding="utf-8")
        blocks = re.findall(r"```yaml\n(.*?)```", specification, re.S)
        self.assertEqual(blocks[0], (FIXTURE / f"{STAGES}/plan.review.yaml").read_text(encoding="utf-8"))
        self.assertEqual(blocks[1], (FIXTURE / LINE).read_text(encoding="utf-8"))
        graph = specification.split("The inferred graph of the example Line, as the Artifacts define it:\n\n```text\n", 1)[1].split("```", 1)[0]
        self.assertEqual(self.graph().stdout, graph)

    def test_repository_has_no_runtime_code_or_dependencies(self) -> None:
        requirements = (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines()
        self.assertEqual([line for line in requirements if line.strip() and not line.startswith("#")], [])
        for suffix in (".sh", ".js", ".ts"):
            self.assertEqual(list(ROOT.glob(f"**/*{suffix}")) and [p for p in ROOT.glob(f"**/*{suffix}") if ".venv" not in p.parts], [])


if __name__ == "__main__":
    unittest.main()
