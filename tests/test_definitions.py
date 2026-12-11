from __future__ import annotations

import importlib.util
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("definition_validator", ROOT / "scripts" / "validate_definitions.py")
assert SPEC and SPEC.loader
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class DefinitionValidationTests(unittest.TestCase):
    def copy_repository(self) -> tuple[tempfile.TemporaryDirectory[str], Path]:
        temporary_directory = tempfile.TemporaryDirectory()
        destination = Path(temporary_directory.name) / "ai-factory"
        shutil.copytree(ROOT, destination, ignore=shutil.ignore_patterns(".git", ".venv", "__pycache__"))
        return temporary_directory, destination

    def test_media_factory_definitions_are_connected(self) -> None:
        result = subprocess.run([sys.executable, "scripts/validate_definitions.py"], cwd=ROOT, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Definition validation passed.", result.stdout)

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

    def test_validator_rejects_an_unknown_stage_in_a_line(self) -> None:
        errors = self.mutate("factories/media/lines/newsletter-to-video.yaml", "  - content.extract\n", "  - content.extract\n  - missing.stage\n")
        self.assertIn("Line 'newsletter-to-video': unknown Stage 'missing.stage'", errors)

    def test_validator_rejects_a_stage_cycle(self) -> None:
        errors = self.mutate("factories/media/stages/content.extract.yaml", "  - newsletter\n", "  - newsletter\n  - video-blueprint\n")
        self.assertIn("Line 'newsletter-to-video': Stage dependencies contain a cycle", errors)

    def test_validator_rejects_a_stage_input_without_an_upstream_producer(self) -> None:
        errors = self.mutate("factories/media/lines/newsletter-to-video.yaml", "  - newsletter\n", "")
        self.assertIn(
            "Line 'newsletter-to-video': Stage 'content.extract' input Artifact 'newsletter' has no Line input or upstream producer",
            errors,
        )

    def test_validator_rejects_an_input_with_two_providers(self) -> None:
        errors = self.mutate("factories/media/stages/content.extract.yaml", "output_artifacts:\n  - content-brief\n", "output_artifacts:\n  - content-brief\n  - narrative\n")
        self.assertIn("Line 'newsletter-to-video': Stage 'subtitles.generate' input Artifact 'narrative' has more than one provider", errors)

    def test_validator_rejects_an_unconsumed_line_input(self) -> None:
        errors = self.mutate("factories/media/lines/newsletter-to-video.yaml", "  - production-profile\n", "  - production-profile\n  - video-package\n")
        self.assertIn("Line 'newsletter-to-video': input 'video-package' is not consumed", errors)

    def test_validator_rejects_a_factory_output_no_line_produces(self) -> None:
        errors = self.mutate("factories/media/factory.yaml", "outputs:\n", "outputs:\n  - newsletter\n")
        self.assertIn("Factory 'media': no Line produces output 'newsletter'", errors)

    def test_validator_rejects_a_stage_no_line_uses(self) -> None:
        temporary_directory, repository = self.copy_repository()
        self.addCleanup(temporary_directory.cleanup)
        source = repository / "factories/media/stages/content.extract.yaml"
        (repository / "factories/media/stages/orphan.extract.yaml").write_text(source.read_text(encoding="utf-8").replace("id: content.extract", "id: orphan.extract"), encoding="utf-8")
        self.assertIn("Stage 'orphan.extract': not used by any Line", VALIDATOR.validate(repository))

    def test_validator_rejects_a_skill_that_shares_a_stage_id(self) -> None:
        temporary_directory, repository = self.copy_repository()
        self.addCleanup(temporary_directory.cleanup)
        skill = repository / "skills/media/media.encoding/skill.yaml"
        skill.write_text(skill.read_text(encoding="utf-8").replace("id: media.encoding", "id: video.render"), encoding="utf-8")
        self.assertIn("Skill 'video.render': id collides with Stage 'video.render'", VALIDATOR.validate(repository))

    def test_validator_rejects_removed_stage_fields(self) -> None:
        errors = self.append("factories/media/stages/content.extract.yaml", "\ndepends_on:\n  - missing.stage\n")
        self.assertIn("factories/media/stages/content.extract.yaml: unsupported field 'depends_on'", errors)

    def test_validator_rejects_an_executor_that_conflicts_with_deterministic_mode(self) -> None:
        errors = self.mutate("factories/media/stages/video.render.yaml", "executor: logic", "executor: agent")
        self.assertIn("Stage 'video.render': deterministic mode requires executor 'logic'", errors)

    def test_validator_rejects_an_invalid_acceptance_mapping(self) -> None:
        errors = self.mutate("factories/media/stages/video.render.yaml", "  media-integrity:", "  Media-Integrity:")
        self.assertTrue(any("does not match required pattern" in error for error in errors))
        errors = self.mutate("factories/media/stages/video.render.yaml", "acceptance:\n  media-integrity: The video plays end to end.\n  delivery-format-valid: The video properties match the declared delivery format.\n", "acceptance:\n")
        self.assertTrue(any("acceptance" in error for error in errors))

    def test_validator_rejects_a_version_that_disagrees_across_files(self) -> None:
        errors = self.mutate("README.md", "Version 0.7.3.", "Version 0.7.2.")
        self.assertTrue(any(error.startswith("README.md: states a different version") for error in errors))
        errors = self.mutate("CHANGELOG.md", "## 0.7.3", "## 0.7.2")
        self.assertTrue(any(error.startswith("CHANGELOG.md: newest entry") for error in errors))
        errors = self.mutate("docs/specification.md", "Version: 0.7.3", "Version: 0.7.2")
        self.assertTrue(any(error.startswith("docs/specification.md: states a different version") for error in errors))

    def test_specification_graph_matches_the_definitions(self) -> None:
        specification = (ROOT / "docs/specification.md").read_text(encoding="utf-8")
        block = specification.split("Expected output for the current Line:\n\n```text\n", 1)[1].split("```", 1)[0]
        result = subprocess.run([sys.executable, "scripts/validate_definitions.py", "--graph"], cwd=ROOT, capture_output=True, text=True, check=False)
        self.assertIn(block, result.stdout)

    def test_specification_stage_table_matches_the_definitions(self) -> None:
        specification = (ROOT / "docs/specification.md").read_text(encoding="utf-8")
        section = specification.split("## 12. ", 1)[1].split("## 13. ", 1)[0]
        rows = [line for line in section.splitlines() if line.startswith("| `")]
        self.assertEqual(len(rows), 10)
        for row in rows:
            cells = [cell.strip() for cell in row.strip("|").split("|")]
            stage = VALIDATOR.parse_yaml((ROOT / f"factories/media/stages/{cells[0].strip('`')}.yaml").read_text(encoding="utf-8"))
            skills = [] if cells[1] == "none" else re.findall(r"`([^`]+)`", cells[1])
            self.assertEqual(stage.get("skills", []), skills, cells[0])
            self.assertEqual(stage["execution"].get("executor"), cells[2].strip("`") or None, cells[0])
            self.assertEqual(stage["acceptance"], dict(re.findall(r"`([a-z-]+)`: (.+?)(?= `[a-z-]+`: |$)", cells[3])), cells[0])

    def test_graph_prints_the_inferred_production_graph(self) -> None:
        result = subprocess.run([sys.executable, "scripts/validate_definitions.py", "--graph"], cwd=ROOT, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("newsletter-to-video 1.0.0\n", result.stdout)
        self.assertIn("  video.render            <- timeline.compose, quality.evaluate\n", result.stdout)
        self.assertIn("  deliverables.package    <- quality.evaluate, video.render, thumbnail.generate, subtitles.generate\n", result.stdout)

    def test_newsletter_to_video_is_one_profile_driven_production_line(self) -> None:
        line = VALIDATOR.parse_yaml((ROOT / "factories/media/lines/newsletter-to-video.yaml").read_text(encoding="utf-8"))
        self.assertEqual(line["version"], "1.0.0")
        self.assertEqual(line["input_artifacts"], ["newsletter", "brand-profile", "production-profile"])
        self.assertEqual(line["output_artifacts"], ["video", "thumbnail", "subtitles", "video-package"])
        self.assertEqual(line["stages"], [
            "content.extract", "video.blueprint.design", "assets.produce", "assets.review",
            "timeline.compose", "quality.evaluate", "video.render", "thumbnail.generate",
            "subtitles.generate", "deliverables.package",
        ])

    def test_web_factory_connects_three_lines_through_artifacts(self) -> None:
        result = subprocess.run([sys.executable, "scripts/validate_definitions.py", "--graph"], cwd=ROOT, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        for expected in (
            "website-production 0.1.0\n",
            "website-maintenance 0.1.0\n",
            "website-audit 0.1.0\n",
            "  site.build     <- site.plan, content.write, design.define\n",
            "  change.propose  <- site.audit\n",
        ):
            self.assertIn(expected, result.stdout)

    def test_web_lines_share_stages_and_artifacts(self) -> None:
        lines = {
            name: VALIDATOR.parse_yaml((ROOT / f"factories/web/lines/{name}.yaml").read_text(encoding="utf-8"))
            for name in ("website-production", "website-maintenance", "website-audit")
        }
        self.assertTrue({"site.evaluate", "site.release"} <= set(lines["website-production"]["stages"]) & set(lines["website-maintenance"]["stages"]))
        self.assertIn("change-request", lines["website-audit"]["output_artifacts"])
        self.assertIn("change-request", lines["website-maintenance"]["input_artifacts"])
        quality = VALIDATOR.parse_yaml((ROOT / "factories/web/stages/site.evaluate.yaml").read_text(encoding="utf-8"))
        self.assertEqual(quality["output_artifacts"], ["quality-report"])

    def test_validator_requires_a_provider_for_the_maintenance_baseline(self) -> None:
        errors = self.mutate("factories/web/lines/website-maintenance.yaml", "  - site-baseline\n", "  - site-release\n")
        self.assertIn("Line 'website-maintenance': Stage 'change.plan' input Artifact 'site-baseline' has no Line input or upstream producer", errors)

    def test_premium_artifact_contracts_are_defined(self) -> None:
        for artifact_id in (
            "production-profile", "video-blueprint", "asset-set", "approved-asset-set",
            "quality-report", "video-package",
        ):
            self.assertTrue((ROOT / "artifacts" / artifact_id / "artifact.yaml").is_file())

    def test_validator_rejects_a_missing_stage_objective(self) -> None:
        temporary_directory, repository = self.copy_repository()
        self.addCleanup(temporary_directory.cleanup)
        path = repository / "factories/media/stages/content.extract.yaml"
        path.write_text(path.read_text(encoding="utf-8").replace("objective: Extract a structured brief from a newsletter.\n", ""), encoding="utf-8")
        self.assertTrue(any("missing required field 'objective'" in error for error in VALIDATOR.validate(repository)))

    def test_validator_rejects_a_missing_skill_entrypoint(self) -> None:
        temporary_directory, repository = self.copy_repository()
        self.addCleanup(temporary_directory.cleanup)
        path = repository / "skills/foundation/text.extract/SKILL.md"
        path.unlink()
        self.assertTrue(any("missing implementation entrypoint 'SKILL.md'" in error for error in VALIDATOR.validate(repository)))


if __name__ == "__main__":
    unittest.main()
