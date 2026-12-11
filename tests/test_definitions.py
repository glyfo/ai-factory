from __future__ import annotations

import importlib.util
from pathlib import Path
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

    def test_validator_rejects_an_unknown_stage_dependency(self) -> None:
        temporary_directory, repository = self.copy_repository()
        self.addCleanup(temporary_directory.cleanup)
        path = repository / "factories/media/stages/content.extract.yaml"
        path.write_text(path.read_text(encoding="utf-8") + "\ndepends_on:\n  - missing.stage\n", encoding="utf-8")
        self.assertIn("Line 'newsletter-to-video': unknown Stage dependency 'missing.stage'", VALIDATOR.validate(repository))

    def test_validator_rejects_a_stage_cycle(self) -> None:
        temporary_directory, repository = self.copy_repository()
        self.addCleanup(temporary_directory.cleanup)
        path = repository / "factories/media/stages/content.extract.yaml"
        path.write_text(path.read_text(encoding="utf-8") + "\ndepends_on:\n  - video.blueprint.design\n", encoding="utf-8")
        self.assertIn("Line 'newsletter-to-video': Stage dependencies contain a cycle", VALIDATOR.validate(repository))

    def test_validator_rejects_a_stage_input_without_an_upstream_producer(self) -> None:
        temporary_directory, repository = self.copy_repository()
        self.addCleanup(temporary_directory.cleanup)
        path = repository / "factories/media/stages/content.extract.yaml"
        path.write_text(
            path.read_text(encoding="utf-8").replace("  - newsletter\n", "  - video\n", 1),
            encoding="utf-8",
        )
        self.assertIn(
            "Line 'newsletter-to-video': Stage 'content.extract' input Artifact 'video' has no Line input or upstream producer",
            VALIDATOR.validate(repository),
        )

    def test_newsletter_to_video_is_one_profile_driven_production_line(self) -> None:
        line = VALIDATOR.parse_yaml((ROOT / "factories/media/lines/newsletter-to-video.yaml").read_text(encoding="utf-8"))
        self.assertEqual(line["version"], "1.0.0")
        self.assertEqual(line["inputs"], ["newsletter", "brand-profile", "production-profile"])
        self.assertEqual(line["outputs"], ["video", "thumbnail", "subtitles", "video-package"])
        self.assertEqual(line["stages"], [
            "content.extract", "video.blueprint.design", "assets.produce", "assets.review",
            "timeline.compose", "quality.evaluate", "video.render", "thumbnail.generate",
            "subtitles.generate", "deliverables.package",
        ])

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
