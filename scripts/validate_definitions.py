#!/usr/bin/env python3
"""Validate references between AI Factory YAML definitions."""

from __future__ import annotations

from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]


def parse_scalar(value: str) -> object:
    if value in {"true", "false"}:
        return value == "true"
    if value.startswith('"') and value.endswith('"'):
        return value[1:-1]
    return value


def parse_yaml(source: str) -> dict[str, object]:
    """Parse the small YAML subset used by repository definitions.

    Definitions are deliberately restricted to mappings, string scalars and
    indented string lists. Complex YAML belongs in an Artifact payload, not a
    domain definition.
    """
    tokens: list[tuple[int, str]] = []
    for raw_line in source.splitlines():
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        tokens.append((len(raw_line) - len(raw_line.lstrip()), stripped))

    def parse_block(index: int, indent: int) -> tuple[object, int]:
        if index >= len(tokens) or tokens[index][0] < indent:
            return {}, index
        is_list = tokens[index][1].startswith("- ")
        result: object = [] if is_list else {}
        while index < len(tokens) and tokens[index][0] == indent:
            _, content = tokens[index]
            if is_list:
                if not content.startswith("- "):
                    raise ValueError("cannot mix list and mapping entries")
                assert isinstance(result, list)
                result.append(parse_scalar(content[2:].strip()))
                index += 1
                continue
            if content.startswith("- ") or ":" not in content:
                raise ValueError(f"invalid mapping entry '{content}'")
            key, value = content.split(":", 1)
            assert isinstance(result, dict)
            if value.strip():
                result[key] = parse_scalar(value.strip())
                index += 1
                continue
            index += 1
            if index >= len(tokens) or tokens[index][0] <= indent:
                result[key] = {}
                continue
            child_indent = tokens[index][0]
            result[key], index = parse_block(index, child_indent)
        return result, index

    document, next_index = parse_block(0, 0)
    if next_index != len(tokens) or not isinstance(document, dict):
        raise ValueError("expected a single YAML mapping")
    return document


def load_yaml_files(pattern: str) -> list[tuple[Path, dict[str, object]]]:
    definitions: list[tuple[Path, dict[str, object]]] = []
    for path in sorted(ROOT.glob(pattern)):
        with path.open(encoding="utf-8") as source:
            try:
                data = parse_yaml(source.read())
            except ValueError as error:
                raise ValueError(f"{path.relative_to(ROOT)}: {error}") from error
        definitions.append((path, data))
    return definitions


def ids(definitions: list[tuple[Path, dict[str, object]]]) -> set[str]:
    return {str(item["id"]) for _, item in definitions if "id" in item}


def as_string_list(data: dict[str, object], field: str, path: Path, errors: list[str]) -> list[str]:
    value = data.get(field)
    if not isinstance(value, list) or not value:
        errors.append(f"{path.relative_to(ROOT)}: '{field}' must be a non-empty list")
        return []
    if not all(isinstance(item, str) for item in value):
        errors.append(f"{path.relative_to(ROOT)}: '{field}' must contain only strings")
        return []
    return value


def missing_references(
    values: list[str], available: set[str], kind: str, path: Path, errors: list[str]
) -> None:
    for value in values:
        if value not in available:
            errors.append(f"{path.relative_to(ROOT)}: unknown {kind} '{value}'")


def validate() -> list[str]:
    errors: list[str] = []
    artifacts = load_yaml_files("artifacts/**/artifact.yaml")
    skills = load_yaml_files("skills/**/skill.yaml")
    factories = load_yaml_files("factories/**/factory.yaml")
    lines = load_yaml_files("factories/**/lines/*.yaml")
    stages = load_yaml_files("factories/**/stages/*.yaml")

    artifact_ids = ids(artifacts)
    skill_ids = ids(skills)
    line_ids = ids(lines)
    stage_ids = ids(stages)

    if not factories:
        errors.append("No Factory definitions found")

    for path, factory in factories:
        missing_references(as_string_list(factory, "outputs", path, errors), artifact_ids, "Artifact", path, errors)
        missing_references(as_string_list(factory, "lines", path, errors), line_ids, "Line", path, errors)

    for path, line in lines:
        missing_references(as_string_list(line, "inputs", path, errors), artifact_ids, "Artifact", path, errors)
        missing_references(as_string_list(line, "outputs", path, errors), artifact_ids, "Artifact", path, errors)
        missing_references(as_string_list(line, "stages", path, errors), stage_ids, "Stage", path, errors)

    for path, stage in stages:
        missing_references(as_string_list(stage, "inputs", path, errors), artifact_ids, "Artifact", path, errors)
        missing_references(as_string_list(stage, "outputs", path, errors), artifact_ids, "Artifact", path, errors)
        missing_references(as_string_list(stage, "skills", path, errors), skill_ids, "Skill", path, errors)
        as_string_list(stage, "acceptance", path, errors)
        execution = stage.get("execution")
        if not isinstance(execution, dict) or execution.get("mode") not in {
            "exploratory",
            "adaptive",
            "guided",
            "deterministic",
        }:
            errors.append(f"{path.relative_to(ROOT)}: execution.mode must be a supported mode")

    return errors


def main() -> int:
    errors = validate()
    if errors:
        print("Definition validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print("Definition validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
