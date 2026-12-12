"""Scenario validation for every Factory of the repository.

A scenario is representable when the definitions contain the Lines, Artifacts and
acceptance criteria it needs and the Artifacts can flow between its Lines. These
checks never execute a Run, and they check identifiers only: a Line of one Factory can
take as input an Artifact that a Line of another Factory produces, and the test follows
that flow by Artifact id. Scenarios that need execution are classified as
runtime-integration or outcome-evaluation and are not reported as executed.
"""

from __future__ import annotations

import re
import subprocess
import sys
import unittest

from support import ROOT, factory_definitions, load, strings

FACTORIES = sorted(path.name for path in (ROOT / "reference/factories").iterdir() if path.is_dir())
DEFINITIONS = {factory: factory_definitions(factory) for factory in FACTORIES}
LINES = {line_id: line for definitions in DEFINITIONS.values() for line_id, line in definitions["lines"].items()}
STAGES = {stage_id: stage for definitions in DEFINITIONS.values() for stage_id, stage in definitions["stages"].items()}
SCENARIOS = {
    factory: {path.stem: load(path) for path in sorted((ROOT / f"reference/use-cases/{factory}/scenarios").glob("*.yaml"))}
    for factory in FACTORIES
}
CLASSES = {"representable", "runtime-integration", "outcome-evaluation"}


def every_scenario():
    for factory, scenarios in SCENARIOS.items():
        for scenario_id, scenario in scenarios.items():
            yield factory, scenario_id, scenario


class ScenarioTests(unittest.TestCase):
    def test_scenario_ids_are_numbered_from_one_without_gaps(self) -> None:
        for factory, scenarios in SCENARIOS.items():
            prefix = factory.upper()
            self.assertEqual(sorted(scenarios), [f"{prefix}-{number:02d}" for number in range(1, len(scenarios) + 1)], factory)

    def test_every_scenario_states_its_class_and_references(self) -> None:
        for _, scenario_id, scenario in every_scenario():
            self.assertEqual(scenario["id"], scenario_id)
            self.assertIn(scenario["validation"], CLASSES, scenario_id)
            for field in ("title", "expected"):
                self.assertTrue(str(scenario.get(field, "")).strip(), f"{scenario_id} {field}")
            for field in ("lines", "output_artifacts", "acceptance", "operations", "rules"):
                self.assertTrue(strings(scenario, field), f"{scenario_id} {field}")

    def test_scenario_lines_exist(self) -> None:
        for _, scenario_id, scenario in every_scenario():
            for line in strings(scenario, "lines"):
                self.assertIn(line, LINES, f"{scenario_id} refers to missing Line {line}")

    def test_scenario_artifacts_flow_between_its_lines(self) -> None:
        """Every Line input is an input of the scenario, materialized by Operations, or produced by an earlier Line."""
        for _, scenario_id, scenario in every_scenario():
            available = set(strings(scenario, "input_artifacts")) | set(strings(scenario, "materialized_artifacts"))
            for line_id in strings(scenario, "lines"):
                missing = set(strings(LINES[line_id], "input_artifacts")) - available
                self.assertFalse(missing, f"{scenario_id}: Line {line_id} lacks inputs {sorted(missing)}")
                available |= set(strings(LINES[line_id], "output_artifacts"))

    def test_scenario_outputs_are_produced_by_its_lines(self) -> None:
        for _, scenario_id, scenario in every_scenario():
            produced = {artifact for line in strings(scenario, "lines") for artifact in strings(LINES[line], "output_artifacts")}
            self.assertFalse(set(strings(scenario, "output_artifacts")) - produced, scenario_id)

    def test_scenario_inputs_are_declared_by_its_lines(self) -> None:
        for _, scenario_id, scenario in every_scenario():
            declared = {artifact for line in strings(scenario, "lines") for artifact in strings(LINES[line], "input_artifacts")}
            self.assertFalse(set(strings(scenario, "input_artifacts")) - declared, scenario_id)

    def test_scenario_acceptance_refers_to_real_criteria_of_its_lines(self) -> None:
        for _, scenario_id, scenario in every_scenario():
            stages = {stage for line in strings(scenario, "lines") for stage in strings(LINES[line], "stages")}
            for reference in strings(scenario, "acceptance"):
                stage_id, _, criterion = reference.rpartition(".")
                self.assertIn(stage_id, stages, f"{scenario_id}: {reference}")
                self.assertIn(criterion, STAGES[stage_id]["acceptance"], f"{scenario_id}: {reference}")

    def test_scenarios_that_say_they_cannot_be_executed_are_not_classed_as_representable(self) -> None:
        pattern = re.compile(r"cannot be (executed|exercised)|needs an engine|needs a runtime|not executed here", re.I)
        for _, scenario_id, scenario in every_scenario():
            says_so = any(pattern.search(sentence) for sentence in strings(scenario, "operations") + [str(scenario["expected"])])
            if says_so:
                self.assertNotEqual(scenario["validation"], "representable", scenario_id)
        classes = {scenario["validation"] for _, _, scenario in every_scenario()}
        self.assertTrue(classes & {"runtime-integration", "outcome-evaluation"}, "no scenario shows a case that needs execution")

    def test_a_scenario_can_cross_factories_and_still_flow_by_artifact_id(self) -> None:
        owners = {line_id: factory for factory, definitions in DEFINITIONS.items() for line_id in definitions["lines"]}
        crossing = [scenario_id for _, scenario_id, scenario in every_scenario() if len({owners[line] for line in strings(scenario, "lines")}) > 1]
        self.assertTrue(crossing, "no scenario follows an Artifact from one Factory to another")

    def test_the_graph_document_equals_the_validator_output(self) -> None:
        result = subprocess.run([sys.executable, "conformance/validate_definitions.py", "--graph"], cwd=ROOT, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        blocks = re.split(r"(?m)^(?=\S)", result.stdout)
        for factory in FACTORIES:
            document = (ROOT / f"reference/use-cases/{factory}/graph.md").read_text(encoding="utf-8")
            own = [block for block in blocks if block.split(" ", 1)[0] in DEFINITIONS[factory]["lines"]]
            self.assertEqual(len(own), len(DEFINITIONS[factory]["lines"]), factory)
            for block in own:
                self.assertIn(block, document, factory)

    def test_the_use_case_document_lists_every_scenario_with_its_class(self) -> None:
        for factory, scenarios in SCENARIOS.items():
            document = (ROOT / f"reference/use-cases/{factory}.md").read_text(encoding="utf-8")
            prefix = factory.upper()
            rows = re.findall(rf"^\| \[({prefix}-\d+)\]\({factory}/scenarios/{prefix}-\d+\.yaml\) \|.*\| (representable|runtime-integration|outcome-evaluation) \|", document, re.M)
            self.assertEqual(dict(rows), {scenario_id: scenario["validation"] for scenario_id, scenario in scenarios.items()}, factory)

    def test_the_use_case_document_lists_every_line_with_its_stage_count(self) -> None:
        for factory, definitions in DEFINITIONS.items():
            document = (ROOT / f"reference/use-cases/{factory}.md").read_text(encoding="utf-8")
            for line_id, line in definitions["lines"].items():
                self.assertIn(f"| `{line_id}` | {len(strings(line, 'stages'))} |", document, factory)


if __name__ == "__main__":
    unittest.main()
