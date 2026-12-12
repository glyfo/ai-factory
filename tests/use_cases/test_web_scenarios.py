"""Scenario validation for the Web Factory.

A scenario is representable when the definitions contain the Lines, Artifacts and
acceptance criteria it needs and the Artifacts can flow between its Lines. These
checks never execute a Run. Scenarios that need execution are classified as
runtime-integration or outcome-evaluation and are not reported as executed.
"""

from __future__ import annotations

import re
import subprocess
import sys
import unittest

from support import ROOT, factory_definitions, load, strings

SCENARIOS = {path.stem: load(path) for path in sorted((ROOT / "docs/use-cases/web/scenarios").glob("WEB-*.yaml"))}
WEB = factory_definitions("web")
CLASSES = {"representable", "runtime-integration", "outcome-evaluation"}
GAPS = set(re.findall(r"^gap_id: (GAP-\d+)$", (ROOT / "docs/architecture/gap-register.md").read_text(encoding="utf-8"), re.M))


class WebScenarioTests(unittest.TestCase):
    def test_the_twenty_two_required_scenarios_exist(self) -> None:
        self.assertEqual(sorted(SCENARIOS), [f"WEB-{number:02d}" for number in range(1, 23)])

    def test_every_scenario_states_its_class_and_references(self) -> None:
        for scenario_id, scenario in SCENARIOS.items():
            self.assertEqual(scenario["id"], scenario_id)
            self.assertIn(scenario["validation"], CLASSES, scenario_id)
            for field in ("title", "expected"):
                self.assertTrue(str(scenario.get(field, "")).strip(), f"{scenario_id} {field}")
            for field in ("lines", "output_artifacts", "acceptance", "operations", "rules"):
                self.assertTrue(strings(scenario, field), f"{scenario_id} {field}")
            for gap in strings(scenario, "gaps"):
                self.assertIn(gap, GAPS, f"{scenario_id} refers to {gap}")

    def test_scenario_lines_exist(self) -> None:
        for scenario_id, scenario in SCENARIOS.items():
            for line in strings(scenario, "lines"):
                self.assertIn(line, WEB["lines"], f"{scenario_id} refers to missing Line {line}")

    def test_scenario_artifacts_flow_between_its_lines(self) -> None:
        """Every Line input is an input of the scenario, materialized by Operations, or produced by an earlier Line."""
        for scenario_id, scenario in SCENARIOS.items():
            available = set(strings(scenario, "input_artifacts")) | set(strings(scenario, "materialized_artifacts"))
            for line_id in strings(scenario, "lines"):
                line = WEB["lines"][line_id]
                missing = set(strings(line, "input_artifacts")) - available
                self.assertFalse(missing, f"{scenario_id}: Line {line_id} lacks inputs {sorted(missing)}")
                available |= set(strings(line, "output_artifacts"))

    def test_scenario_outputs_are_produced_by_its_lines(self) -> None:
        for scenario_id, scenario in SCENARIOS.items():
            produced = {artifact for line in strings(scenario, "lines") for artifact in strings(WEB["lines"][line], "output_artifacts")}
            self.assertFalse(set(strings(scenario, "output_artifacts")) - produced, scenario_id)

    def test_scenario_inputs_are_declared_by_its_lines(self) -> None:
        for scenario_id, scenario in SCENARIOS.items():
            declared = {artifact for line in strings(scenario, "lines") for artifact in strings(WEB["lines"][line], "input_artifacts")}
            self.assertFalse(set(strings(scenario, "input_artifacts")) - declared, scenario_id)

    def test_scenario_acceptance_refers_to_real_criteria_of_its_lines(self) -> None:
        for scenario_id, scenario in SCENARIOS.items():
            stages = {stage for line in strings(scenario, "lines") for stage in strings(WEB["lines"][line], "stages")}
            for reference in strings(scenario, "acceptance"):
                stage_id, _, criterion = reference.rpartition(".")
                self.assertIn(stage_id, stages, f"{scenario_id}: {reference}")
                self.assertIn(criterion, WEB["stages"][stage_id]["acceptance"], f"{scenario_id}: {reference}")

    def test_scenarios_that_need_execution_are_not_classed_as_representable(self) -> None:
        classes = {scenario_id: scenario["validation"] for scenario_id, scenario in SCENARIOS.items()}
        self.assertEqual(classes["WEB-14"], "outcome-evaluation")
        self.assertEqual(classes["WEB-16"], "runtime-integration")
        self.assertEqual(classes["WEB-18"], "runtime-integration")

    def test_the_graph_document_equals_the_validator_output(self) -> None:
        result = subprocess.run([sys.executable, "scripts/validate_definitions.py", "--graph"], cwd=ROOT, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        document = (ROOT / "docs/use-cases/web/graph.md").read_text(encoding="utf-8")
        blocks = re.split(r"(?m)^(?=\S)", result.stdout)
        web_blocks = [block for block in blocks if block.split(" ", 1)[0] in WEB["lines"]]
        self.assertEqual(len(web_blocks), len(WEB["lines"]))
        for block in web_blocks:
            self.assertIn(block, document)

    def test_the_use_case_document_lists_every_scenario_with_its_class(self) -> None:
        document = (ROOT / "docs/use-cases/web.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\| \[(WEB-\d+)\]\(web/scenarios/WEB-\d+\.yaml\) \|.*\| (representable|runtime-integration|outcome-evaluation) \|", document, re.M)
        self.assertEqual(dict(rows), {scenario_id: scenario["validation"] for scenario_id, scenario in SCENARIOS.items()})

    def test_the_use_case_document_counts_match_the_definitions(self) -> None:
        document = (ROOT / "docs/use-cases/web.md").read_text(encoding="utf-8")
        self.assertIn(f"{len(WEB['lines'])} Lines", document.replace("Nine Lines", "9 Lines"))
        for line_id, line in WEB["lines"].items():
            self.assertIn(f"| `{line_id}` | {len(strings(line, 'stages'))} |", document)

    def test_every_gap_in_the_register_is_well_formed(self) -> None:
        text = (ROOT / "docs/architecture/gap-register.md").read_text(encoding="utf-8")
        categories = {"Definition", "Artifact Contract", "Operations", "Validation", "Documentation", "Runtime", "Business Model"}
        scopes = {"Factory Definition", "Factory Operations", "Factory Business Output", "Conformance Framework", "Reference Use Case", "Runtime Implementation", "Documentation"}
        statuses = {"Candidate", "Confirmed", "Resolved by existing specification", "Resolved through documentation", "Resolved through domain contracts",
                    "Deferred to Operations or runtime", "Accepted for architectural evolution", "Rejected"}
        blocks = re.findall(r"```yaml\n(.*?)```", text, re.S)
        self.assertEqual(len(blocks), len(GAPS))
        for block in blocks:
            gap = __import__("support").VALIDATOR.parse_yaml(block)
            self.assertIn(gap["category"], categories, gap["gap_id"])
            self.assertIn(gap["status"], statuses, gap["gap_id"])
            self.assertIn(gap["scope"], scopes, gap["gap_id"])
            self.assertIn(gap["scenario"], SCENARIOS, gap["gap_id"])
            for field in ("requirement", "existing_rule", "observed_limitation", "evidence", "workaround", "proposed_resolution", "target_version"):
                self.assertTrue(str(gap.get(field, "")).strip(), f"{gap['gap_id']} {field}")

    def test_confirmed_gaps_cite_evidence_in_the_repository(self) -> None:
        text = (ROOT / "docs/architecture/gap-register.md").read_text(encoding="utf-8")
        for block in re.findall(r"```yaml\n(.*?)```", text, re.S):
            gap = __import__("support").VALIDATOR.parse_yaml(block)
            if gap["status"] == "Confirmed":
                paths = re.findall(r"(?:factories|docs|skills|artifacts)/[\w./-]+", str(gap["evidence"]))
                self.assertTrue(paths or "WEB-" in str(gap["evidence"]), gap["gap_id"])
                for path in paths:
                    self.assertTrue((ROOT / path.rstrip(".,")).exists(), f"{gap['gap_id']}: {path}")


if __name__ == "__main__":
    unittest.main()
