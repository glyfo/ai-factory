"""Conformance material for AIFact packages (section 9 of the specification).

AI Factory Core holds no implementation of the package format. These tests check the material that Core owns:
the schemas, the schema subset of the validator, and the example packages as fixtures. Reading, validating,
packing and accepting packages are verified by an implementation, not here.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

from support import ROOT, VALIDATOR, load


EXAMPLES = ROOT / "reference" / "packages"
MEDIA_TYPE = "application/vnd.ai-factory.artifact+zip"


def schema(name: str) -> dict:
    return json.loads((ROOT / "spec" / "schemas" / f"{name}.schema.json").read_text(encoding="utf-8"))


def working_manifest(name: str) -> dict:
    return json.loads((EXAMPLES / name / "manifest.json").read_text(encoding="utf-8"))


class PackageMaterialTests(unittest.TestCase):
    def test_every_example_package_is_consistent_with_its_working_directory_and_the_format(self) -> None:
        packages = sorted(EXAMPLES.glob("*.aifact"))
        self.assertGreaterEqual(len(packages), 7)
        for package in packages:
            with self.subTest(package.name), zipfile.ZipFile(package) as archive:
                infos = archive.infolist()
                first = infos[0]
                self.assertEqual((first.filename, first.header_offset, first.compress_type), ("mimetype", 0, zipfile.ZIP_STORED))
                self.assertEqual(archive.read("mimetype"), MEDIA_TYPE.encode())
                manifest = json.loads(archive.read("manifest.json"))
                errors: list[str] = []
                VALIDATOR.validate_value(manifest, schema("aifact-manifest"), "manifest.json", errors)
                self.assertEqual(errors, [])
                listed = {entry["path"]: entry for entry in manifest["files"]}
                present = {info.filename for info in infos} - {"mimetype", "manifest.json"}
                self.assertEqual(set(listed), present)
                for path, entry in listed.items():
                    data = archive.read(path)
                    self.assertEqual((len(data), hashlib.sha256(data).hexdigest()), (entry["size"], entry["sha256"]), path)
                    self.assertEqual(data, (EXAMPLES / package.stem / path).read_bytes(), path)
                self.assertEqual(json.loads(archive.read("manifest.json")), working_manifest(package.stem))
                self.assertIn(manifest["entrypoint"], listed)
                self.assertEqual(manifest["contract"], "contract/artifact.yaml")

    def test_the_examples_cover_every_kind_of_content_and_every_origin(self) -> None:
        origins: set[str] = set()
        media: set[str] = set()
        for directory in sorted(path for path in EXAMPLES.iterdir() if path.is_dir()):
            manifest = working_manifest(directory.name)
            media.update(entry["media_type"] for entry in manifest["files"])
            produced = manifest.get("instance", {}).get("produced_by")
            origins.add("unknown" if produced is None else produced.get("kind", "factory"))
        self.assertEqual(origins, {"direct", "imported", "unknown", "factory"})
        for expected in ("text/markdown", "application/json", "text/html", "image/svg+xml", "image/png"):
            self.assertIn(expected, media)

    def test_an_example_that_a_reference_factory_owns_carries_exactly_the_contract_of_that_factory(self) -> None:
        for name in ("business-strategy", "positioning-statement"):
            self.assertEqual((EXAMPLES / name / "contract" / "artifact.yaml").read_text(encoding="utf-8"), (ROOT / "reference" / "artifacts" / name / "artifact.yaml").read_text(encoding="utf-8"))

    def test_an_example_made_by_one_factory_is_an_input_of_a_line_of_another_factory(self) -> None:
        for artifact, consumer_factory, line in (("business-strategy", "gtm", "positioning-definition"), ("positioning-statement", "web", "presence-development")):
            with self.subTest(artifact):
                self.assertIn(artifact, load(ROOT / "reference" / "factories" / consumer_factory / "lines" / f"{line}.yaml")["input_artifacts"])
                produced = working_manifest(artifact)["instance"]["produced_by"]
                self.assertEqual(sorted(produced), ["factory_version", "line", "run", "stage"])
                self.assertEqual(working_manifest(artifact)["artifact"]["version"], load(ROOT / "reference" / "artifacts" / artifact / "artifact.yaml")["version"])

    def test_the_four_origins_are_represented_and_the_other_forms_are_rejected(self) -> None:
        produced_by = schema("artifact-instance")["properties"]["produced_by"]
        good = [
            {"factory_version": "1.0.0", "line": "l", "stage": "s", "run": "r"},
            {"kind": "direct", "producer": "a person"},
            {"kind": "imported", "source": "somewhere"},
            {"kind": "unknown"},
        ]
        bad = [{"kind": "direct"}, {"kind": "unknown", "producer": "x"}, {"kind": "direct", "producer": "x", "run": "r"}, {"factory_version": "1.0.0", "line": "l"}, {"kind": "factory"}, {}]
        for record in good:
            errors: list[str] = []
            VALIDATOR.validate_value(record, produced_by, "produced_by", errors)
            self.assertEqual(errors, [], record)
        for record in bad:
            errors = []
            VALIDATOR.validate_value(record, produced_by, "produced_by", errors)
            self.assertTrue(errors, record)

    def test_an_artifact_contract_is_valid_on_its_own_without_a_factory_or_a_stage(self) -> None:
        for directory in sorted(path for path in EXAMPLES.iterdir() if path.is_dir()):
            with self.subTest(directory.name):
                result = subprocess.run([sys.executable, "conformance/validate_definitions.py", "--artifact", str(directory / "contract" / "artifact.yaml")], cwd=ROOT, capture_output=True, text=True, check=False)
                self.assertEqual(result.returncode, 0, result.stderr)
        with tempfile.TemporaryDirectory() as name:
            broken = Path(name) / "artifact.yaml"
            broken.write_text("id: Bad Id\nversion: 1\ndescription: x\nformat: json\n", encoding="utf-8")
            result = subprocess.run([sys.executable, "conformance/validate_definitions.py", "--artifact", str(broken)], cwd=ROOT, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 1)
        self.assertIn("missing required field 'contract'", result.stderr)

    def test_the_schema_subset_supports_integer_minimum_and_oneof(self) -> None:
        subset = {"type": "object", "properties": {"n": {"type": "integer", "minimum": 1}, "v": {"oneOf": [{"type": "string", "pattern": "^a$"}, {"type": "string", "pattern": "^b$"}]}}}
        for good in ({"n": 1, "v": "a"}, {"n": 5}):
            errors: list[str] = []
            VALIDATOR.validate_value(good, subset, "x", errors)
            self.assertEqual(errors, [])
        for bad in ({"n": 0}, {"n": True}, {"n": "1"}, {"v": "c"}):
            errors = []
            VALIDATOR.validate_value(bad, subset, "x", errors)
            self.assertTrue(errors, bad)

    def test_the_schema_subset_supports_the_value_keywords_and_the_combinators(self) -> None:
        cases = [
            ({"type": "number", "minimum": 0, "maximum": 1}, [0.5, 1, 0], [1.5, -1, "1", True]),
            ({"type": "boolean"}, [True, False], [1, "true", None]),
            ({"type": "null"}, [None], [0, ""]),
            ({"const": "a"}, ["a"], ["b", 1]),
            ({"type": "string", "maxLength": 3}, ["abc"], ["abcd"]),
            ({"type": "array", "maxItems": 2, "uniqueItems": True}, [[1, 2], []], [[1, 1], [1, 2, 3]]),
            ({"anyOf": [{"type": "string"}, {"type": "integer"}]}, ["a", 1], [None, 1.5]),
            ({"allOf": [{"type": "string"}, {"minLength": 2}]}, ["ab"], ["a", 1]),
            ({"not": {"type": "string"}}, [1, None], ["a"]),
        ]
        for subset, good, bad in cases:
            for value in good:
                errors: list[str] = []
                VALIDATOR.validate_value(value, subset, "x", errors)
                self.assertEqual(errors, [], (subset, value))
            for value in bad:
                errors = []
                VALIDATOR.validate_value(value, subset, "x", errors)
                self.assertTrue(errors, (subset, value))


if __name__ == "__main__":
    unittest.main()
