"""Shared helpers for tests that read the real definitions."""

from __future__ import annotations

import importlib.util
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
_SPEC = importlib.util.spec_from_file_location("definition_validator_support", ROOT / "conformance" / "validate_definitions.py")
assert _SPEC and _SPEC.loader
VALIDATOR = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(VALIDATOR)


def load(path: Path) -> dict[str, object]:
    return VALIDATOR.parse_yaml(path.read_text(encoding="utf-8"))


def factory_definitions(factory_id: str) -> dict[str, dict[str, dict[str, object]]]:
    """Return the Lines, Stages and the Factory of one real Factory, by id."""
    base = ROOT / "reference" / "factories" / factory_id
    return {
        "factory": {factory_id: load(base / "factory.yaml")},
        "lines": {p.stem: load(p) for p in sorted((base / "lines").glob("*.yaml"))},
        "stages": {p.stem: load(p) for p in sorted((base / "stages").glob("*.yaml"))},
    }


def strings(definition: dict[str, object], field: str) -> list[str]:
    value = definition.get(field)
    return [item for item in value if isinstance(item, str)] if isinstance(value, list) else []
