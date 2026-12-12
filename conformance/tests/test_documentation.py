"""Consistency checks between documents, definitions and tests.

These are not a validation level. They keep the documents honest: generated metrics equal the
computed ones, each rule has one authoritative document, and names are used the same way everywhere.
"""

from __future__ import annotations

import importlib.util
import re
import unittest

from support import ROOT, factory_definitions, strings

_SPEC = importlib.util.spec_from_file_location("report_validation", ROOT / "conformance" / "report_validation.py")
assert _SPEC and _SPEC.loader
REPORT = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(REPORT)


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def documents() -> list[str]:
    return sorted(str(p.relative_to(ROOT)) for p in ROOT.rglob("*.md") if ".venv" not in p.parts and "fixtures" not in p.parts)


# A rule sentence and the only documents that may contain it. Scenario files cite the rules they apply.
RULES = {
    "A Line MUST NOT receive and produce the same Artifact type": ("spec/specification.md",),
    "contract change that can break a consumer": ("spec/specification.md",),
    "if it is replaced, does the accepted output of the Line change": ("spec/specification.md",),
    "Every output MUST be validated against its Artifact contract": ("spec/specification.md",),
    "A Stage runs after the Stage that produces each of its input Artifacts": ("spec/specification.md",),
    "Only Operations decides whether a Run or a Stage execution continues": ("spec/specification.md",),
    "Five kinds of validation are kept apart": ("spec/specification.md",),
    "| Each Stage input has exactly one provider.": ("spec/specification.md",),
    "| Every Skill and every Artifact is used by a Stage.": ("spec/specification.md",),
}

STATUS_DOCUMENTS = (
    "spec/models.md", "spec/operations.md", "spec/stage-contract.md", "spec/observability.md", "spec/business-output.md",
    "reference/use-cases/README.md", "reference/use-cases/web.md", "reference/use-cases/candidates.md", "evolution/gap-register.md",
    "evolution/decisions.md", "evolution/proposal-0.8.0.md", "evolution/validation-report.md",
    "evolution/assessment-0.7.4.md", "evolution/evaluation-gtm-factory.md",
)


class DocumentationConsistencyTests(unittest.TestCase):
    def test_generated_blocks_equal_the_computed_ones(self) -> None:
        for path, named in REPORT.generated_blocks(execute=False).items():
            text = path.read_text(encoding="utf-8")
            for name, body in named.items():
                self.assertIn(REPORT.block(name, body), text, f"{path.relative_to(ROOT)} block {name} is out of date: run conformance/report_validation.py --write")

    def test_executed_results_match_the_defined_tests_and_passed(self) -> None:
        text = read("evolution/validation-report.md")
        block = text.split("<!-- generated:executed -->", 1)[1].split("<!-- /generated:executed -->", 1)[0]
        for level, files, pattern in REPORT.LEVELS:
            row = re.search(rf"^\| {re.escape(level)} \| (\d+) \| (.+) \|$", block, re.M)
            self.assertTrue(row, level)
            if pattern is None:
                self.assertEqual(row.group(1), "0")
                self.assertIn("not executed", row.group(2))
            else:
                self.assertEqual(int(row.group(1)), REPORT.defined_tests(files), f"{level}: tests were added or removed, run conformance/report_validation.py --write")
                self.assertEqual(row.group(2), "passed", level)

    def test_every_rule_has_one_authoritative_document(self) -> None:
        for sentence, allowed in RULES.items():
            found = [name for name in documents() if sentence in read(name)] + [
                str(p.relative_to(ROOT)) for p in (ROOT / "reference/use-cases").rglob("*.yaml") if sentence in p.read_text(encoding="utf-8")
            ]
            for name in found:
                self.assertTrue(any(name.startswith(prefix) for prefix in allowed), f"'{sentence}' is restated in {name}")
            self.assertTrue(found, f"'{sentence}' is in no document")

    def test_validation_levels_are_named_the_same_way_everywhere(self) -> None:
        old_names = (re.compile(r"Scenario validation"), re.compile(r"(?<![Bb]usiness )(?<![\w-])Outcome evaluation(?! needs)"))
        historical = ("CHANGELOG.md", "evolution/assessment-0.7.4.md")
        for name in documents():
            if name in historical:
                continue
            for pattern in old_names:
                self.assertIsNone(pattern.search(read(name)), f"{name} uses an old validation level name: {pattern.pattern}")
        specification = read("spec/specification.md")
        for level, _, _ in REPORT.LEVELS:
            self.assertIn(f"| {level} |", specification)
            self.assertIn(f"| {level} |", read("evolution/validation-report.md"))

    def test_use_case_metrics_are_not_presented_as_architecture_metrics(self) -> None:
        pattern = re.compile(r"\b(\d+|nine|forty-two|fifteen|fifty|twenty-two) (Lines|Stages|Skills|Artifact contracts|scenarios)\b", re.I)
        for name in ("README.md", "spec/specification.md", "spec/models.md", "spec/operations.md", "spec/business-output.md", "spec/stage-contract.md", "reference/use-cases/README.md"):
            self.assertIsNone(pattern.search(read(name)), f"{name} states the size of a use case")
        report = read("evolution/validation-report.md")
        self.assertLess(report.index("## Architecture metrics"), report.index("## Use case metrics"))

    def test_architecture_metrics_have_the_expected_meaning(self) -> None:
        metrics = {name: value for name, value, _ in REPORT.architecture_metrics()}
        self.assertEqual(metrics["Core entities"], 5)
        self.assertEqual(metrics["Validation levels"], len(REPORT.LEVELS))
        self.assertEqual(metrics["Factory invariants"], 14)
        specification = read("spec/specification.md")
        rules = specification.split("## 6. Validation rules", 1)[1].split("## 7.", 1)[0]
        # A rule that restates a DEF or VER requirement carries that identifier, so count every row of the table.
        self.assertEqual(metrics["Validator rules"], len(re.findall(r"^\| (?:VAL|DEF|VER)-\d{3} \|", rules, re.M)))
        self.assertEqual(metrics["Definition schemas"], len(list((ROOT / "spec" / "schemas").glob("*.schema.json"))))

    def test_the_documentation_map_points_to_existing_documents(self) -> None:
        readme = read("README.md")
        table = readme.split("### Documentation map", 1)[1].split("## AI Factory Definition", 1)[0]
        links = re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", table)
        self.assertGreaterEqual(len(links), 8)
        for link in links:
            self.assertTrue((ROOT / link).exists(), link)

    def test_every_architecture_document_states_its_status(self) -> None:
        for name in STATUS_DOCUMENTS:
            head = "\n".join(read(name).splitlines()[:8])
            self.assertRegex(head, r"(?m)^Status: ", name)
        self.assertIn("Version: ", "\n".join(read("spec/specification.md").splitlines()[:4]))

    def test_the_business_output_model_adds_no_entity_field_or_rule(self) -> None:
        text = read("spec/business-output.md")
        self.assertIn("adds no entity, field, schema or validator rule", text)
        for schema in (ROOT / "spec" / "schemas").glob("*.json"):
            self.assertNotIn("business", schema.read_text(encoding="utf-8").lower(), schema.name)

    def test_every_relative_link_and_anchor_resolves(self) -> None:
        def slug(heading: str) -> str:
            return re.sub(r"[^a-z0-9 -]", "", heading.lower()).strip().replace(" ", "-")

        anchors = {name: {slug(h) for h in re.findall(r"^#{1,6} (.+)$", read(name), re.M)} for name in documents()}
        for name in documents():
            for target, anchor in re.findall(r"\]\(([^)#\s]*)(#[^)]*)?\)", read(name)):
                if target.startswith("http"):
                    continue
                path = (ROOT / name).parent / target if target else ROOT / name
                self.assertTrue(path.exists(), f"{name}: {target} does not exist")
                if anchor and path.suffix == ".md":
                    relative = str(path.resolve().relative_to(ROOT))
                    self.assertIn(anchor[1:], anchors[relative], f"{name}: {target}{anchor} has no such heading")

    def test_documents_use_no_em_dash(self) -> None:
        for name in documents():
            self.assertNotIn("\u2014", read(name), name)

    def test_the_repository_layout_is_documented_and_every_directory_explains_itself(self) -> None:
        allowed = {".git", ".github", ".venv", ".pytest_cache", "spec", "conformance", "reference", "evolution", "__pycache__"}
        readme = read("README.md")
        layout = readme.split("## Repository layout", 1)[1].split("## Check the repository", 1)[0]
        flat = layout.replace("└── ", "├── ")
        for path in sorted(ROOT.iterdir()):
            if path.is_dir():
                self.assertIn(path.name, allowed, f"unexpected top-level directory {path.name}")
                if not path.name.startswith(".") and path.name != "__pycache__":
                    self.assertIn(f"{path.name}/", layout, f"{path.name} is not in the layout")
                    self.assertTrue((path / "README.md").is_file(), f"{path.name}/README.md is missing")
                    for child in sorted(path.iterdir()):
                        if child.is_dir() and child.name not in {"__pycache__", "fixtures", "use_cases", "foundation", "web"} and not child.name.startswith("."):
                            self.assertIn(f"{child.name}/", flat, f"{path.name}/{child.name} is not in the layout")
                            self.assertTrue((child / "README.md").is_file(), f"{path.name}/{child.name}/README.md is missing")
            else:
                self.assertTrue(path.name in readme or path.name.startswith("."), f"{path.name} is not described")

    def test_the_use_case_template_and_the_standard_list_the_same_sections(self) -> None:
        template = re.findall(r"^## (\d+\. .+)$", read("reference/use-cases/TEMPLATE.md"), re.M)
        standard = read("reference/use-cases/README.md")
        for heading in template:
            title = heading.split(". ", 1)[1].lower()
            self.assertIn(title.split(",")[0].split(" and ")[0].lower()[:12], standard.lower(), heading)

    def test_the_repository_is_named_ai_factory_core_and_is_not_called_an_engine(self) -> None:
        self.assertTrue(read("README.md").startswith("# AI Factory Core\n"))
        self.assertTrue(read("spec/specification.md").startswith("# AI Factory Core Specification\n"))
        self.assertTrue(read("spec/models.md").startswith("# AI Factory Core: "))
        self.assertIn("## Naming", read("spec/models.md"))
        for name in documents():
            self.assertIsNone(re.search(r"AI Factory Core (is|provides|includes) an? (engine|runtime)", read(name)), name)
        for term in ("AI Factory Core", "AI Factory", "Reference Factory", "Engine", "Definition", "Run"):
            self.assertIn(f"| {term} |", read("spec/specification.md"))
        self.assertIn("specification.md#terms", read("spec/models.md"))

    def test_every_requirement_is_indexed_once_and_verified_by_something_real(self) -> None:
        specification = read("spec/specification.md")
        body, annex = specification.split("## Annex A. Requirement index", 1)
        ids = re.findall(r"\b(?:DEF|VAL|OPS|BIZ|UC|VER|CONF)-\d{3}\b", body)
        defined = re.findall(r"\*\*((?:DEF|OPS|BIZ|UC|VER|CONF)-\d{3})\*\*", body) + re.findall(r"^\| ((?:VAL)-\d{3}) \|", body, re.M)
        self.assertEqual(len(defined), len(set(defined)), "a requirement is defined twice")
        rows = re.findall(r"^\| ((?:DEF|VAL|OPS|BIZ|UC|VER|CONF)-\d{3}) \| (.+?) \| (.+) \|$", annex, re.M)
        indexed = [row[0] for row in rows]
        self.assertEqual(len(indexed), len(set(indexed)), "a requirement is indexed twice")
        self.assertEqual(set(defined), set(indexed), "the body and the index list different requirements")
        self.assertTrue(set(ids) <= set(indexed))
        sources = "\n".join(path.read_text(encoding="utf-8") for path in (ROOT / "conformance" / "tests").rglob("test_*.py"))
        for requirement, _, verified in rows:
            self.assertTrue(verified.strip() in ("implementation", "review") or re.findall(r"`(test_\w+)`", verified), f"{requirement} says nothing about how it is verified")
            for name in re.findall(r"`(test_\w+)`", verified):
                self.assertIn(f"def {name}(", sources, f"{requirement} names a test that does not exist: {name}")
        for rule, _, verified in re.findall(r"^\| (VAL-\d{3}) \| .+? \| .+? \| (.+) \|$", body, re.M) and [(r[0], None, r[1]) for r in re.findall(r"^\| (VAL-\d{3}) \| .+? \| .+? \| (.+) \|$", body, re.M)]:
            for name in re.findall(r"`(test_\w+)`", verified):
                self.assertIn(f"def {name}(", sources, f"{rule} names a test that does not exist: {name}")

    def test_the_three_models_and_four_areas_are_in_one_place_each(self) -> None:
        core = read("spec/models.md")
        for model in ("Factory Definition", "Factory Operations", "Factory Business Output"):
            self.assertIn(f"| {model} |", core)
        for area in ("Architecture specification", "Conformance framework", "Reference use cases", "Architecture evolution"):
            self.assertIn(f"| {area} |", read("README.md"))

    def test_gap_scopes_cover_every_gap_and_use_only_the_allowed_scopes(self) -> None:
        register = read("evolution/gap-register.md")
        scopes = re.findall(r"^scope: (.+)$", register, re.M)
        self.assertEqual(len(scopes), len(re.findall(r"^gap_id: ", register, re.M)))
        self.assertTrue(set(scopes) <= {"Factory Definition", "Factory Operations", "Factory Business Output", "Conformance Framework", "Reference Use Case", "Runtime Implementation", "Documentation"})
        for gap_id in re.findall(r"^gap_id: (GAP-\d+)$", register, re.M):
            self.assertIn(f"[{gap_id}](#{gap_id.lower()})", register)

    def test_no_documented_web_factory_count_disagrees_with_the_definitions(self) -> None:
        web = factory_definitions("web")
        document = read("reference/use-cases/web.md")
        self.assertEqual(len(web["lines"]), int(re.search(r"\| Lines \| (\d+) \|", document).group(1)))
        self.assertEqual(len(web["stages"]), int(re.search(r"\| Stages \| (\d+) \|", document).group(1)))
        for line in web["lines"].values():
            self.assertIn(f"`{line['id']}`", document)
            self.assertTrue(strings(line, "stages"))


if __name__ == "__main__":
    unittest.main()
