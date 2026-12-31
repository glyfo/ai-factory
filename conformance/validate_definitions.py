#!/usr/bin/env python3
"""Validate AI Factory definitions and their production graph."""

from __future__ import annotations

import json
from pathlib import Path
import re
import sys
from typing import Any


ROOT = Path(__file__).resolve().parents[1]


def parse_scalar(value: str) -> object:
    if value in {"true", "false"}:
        return value == "true"
    if value.startswith('"') and value.endswith('"'):
        return value[1:-1]
    return value


def parse_yaml(source: str) -> dict[str, object]:
    """Parse mappings, string scalars, and indented string lists."""
    tokens = [(len(line) - len(line.lstrip()), line.strip()) for line in source.splitlines() if line.strip() and not line.lstrip().startswith("#")]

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
            if key in result:
                raise ValueError(f"duplicate key '{key}'")
            if value.strip():
                result[key] = parse_scalar(value.strip())
                index += 1
                continue
            index += 1
            if index >= len(tokens) or tokens[index][0] <= indent:
                result[key] = {}
            else:
                result[key], index = parse_block(index, tokens[index][0])
        return result, index

    document, next_index = parse_block(0, 0)
    if next_index != len(tokens) or not isinstance(document, dict):
        raise ValueError("expected a single YAML mapping")
    return document


def relative(path: Path, root: Path) -> str:
    return str(path.relative_to(root))


def load_yaml_files(root: Path, pattern: str, errors: list[str]) -> list[tuple[Path, dict[str, object]]]:
    definitions: list[tuple[Path, dict[str, object]]] = []
    for path in sorted(root.glob(pattern)):
        try:
            data = parse_yaml(path.read_text(encoding="utf-8"))
        except ValueError as error:
            errors.append(f"{relative(path, root)}: {error}")
            continue
        definitions.append((path, data))
    return definitions


def validate_value(value: object, schema: dict[str, Any], location: str, errors: list[str]) -> None:
    types = {"string": str, "array": list, "object": dict}
    expected_type = schema.get("type")
    if expected_type in types and not isinstance(value, types[expected_type]):
        errors.append(f"{location}: expected {expected_type}")
        return
    numeric = isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected_type == "integer" and (isinstance(value, bool) or not isinstance(value, int)):
        errors.append(f"{location}: expected integer")
        return
    if expected_type == "number" and not numeric:
        errors.append(f"{location}: expected number")
        return
    if expected_type == "boolean" and not isinstance(value, bool):
        errors.append(f"{location}: expected boolean")
        return
    if expected_type == "null" and value is not None:
        errors.append(f"{location}: expected null")
        return
    if "const" in schema and (value != schema["const"] or type(value) is not type(schema["const"])):
        errors.append(f"{location}: must be {schema['const']!r}")
    if numeric:
        if value < schema.get("minimum", value):
            errors.append(f"{location}: must be at least {schema['minimum']}")
        if value > schema.get("maximum", value):
            errors.append(f"{location}: must be at most {schema['maximum']}")
    for keyword, combine in (("allOf", all), ("anyOf", any)):
        branches_for = schema.get(keyword)
        if isinstance(branches_for, list):
            results = []
            for branch in branches_for:
                branch_errors_for: list[str] = []
                validate_value(value, branch, location, branch_errors_for)
                results.append(not branch_errors_for)
            if not combine(results):
                errors.append(f"{location}: must match {'every' if keyword == 'allOf' else 'at least one'} of the allowed forms")
    if isinstance(schema.get("not"), dict):
        negated: list[str] = []
        validate_value(value, schema["not"], location, negated)
        if not negated:
            errors.append(f"{location}: must not match the excluded form")
    branches = schema.get("oneOf")
    if isinstance(branches, list):
        matching = 0
        for branch in branches:
            branch_errors: list[str] = []
            validate_value(value, branch, location, branch_errors)
            matching += not branch_errors
        if matching != 1:
            errors.append(f"{location}: must match exactly one of the allowed forms")
    if isinstance(value, str):
        if len(value) < schema.get("minLength", 0):
            errors.append(f"{location}: must not be empty")
        if len(value) > schema.get("maxLength", len(value)):
            errors.append(f"{location}: must be at most {schema['maxLength']} characters")
        pattern = schema.get("pattern")
        if pattern and not re.fullmatch(pattern, value):
            errors.append(f"{location}: does not match required pattern")
        if "enum" in schema and value not in schema["enum"]:
            errors.append(f"{location}: unsupported value '{value}'")
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            errors.append(f"{location}: must contain at least {schema['minItems']} item(s)")
        if len(value) > schema.get("maxItems", len(value)):
            errors.append(f"{location}: must contain at most {schema['maxItems']} item(s)")
        if schema.get("uniqueItems") is True and len({json.dumps(item, sort_keys=True) for item in value}) != len(value):
            errors.append(f"{location}: items must be unique")
        if isinstance(schema.get("items"), dict):
            for index, item in enumerate(value):
                validate_value(item, schema["items"], f"{location}[{index}]", errors)
    if isinstance(value, dict):
        if len(value) < schema.get("minProperties", 0):
            errors.append(f"{location}: must contain at least {schema['minProperties']} entry(ies)")
        key_schema = schema.get("propertyNames")
        if isinstance(key_schema, dict):
            for key in value:
                validate_value(key, key_schema, f"{location} key '{key}'", errors)
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{location}: missing required field '{key}'")
        properties = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            for key in value:
                if key not in properties:
                    errors.append(f"{location}: unsupported field '{key}'")
        for key, item_schema in properties.items():
            if key in value and isinstance(item_schema, dict):
                validate_value(value[key], item_schema, f"{location}.{key}", errors)
        extra_schema = schema.get("additionalProperties")
        if isinstance(extra_schema, dict):
            for key, item in value.items():
                if key not in properties:
                    validate_value(item, extra_schema, f"{location}.{key}", errors)


def validate_shapes(root: Path, definitions: list[tuple[Path, dict[str, object]]], name: str, errors: list[str]) -> None:
    schema = json.loads((ROOT / "spec" / "schemas" / f"{name}.schema.json").read_text(encoding="utf-8"))
    for path, definition in definitions:
        validate_value(definition, schema, relative(path, root), errors)


def definition_map(definitions: list[tuple[Path, dict[str, object]]], root: Path, errors: list[str]) -> dict[str, dict[str, object]]:
    result: dict[str, dict[str, object]] = {}
    for path, definition in definitions:
        identifier = definition.get("id")
        if not isinstance(identifier, str):
            continue
        if identifier in result:
            errors.append(f"{relative(path, root)}: duplicate ID '{identifier}'")
        else:
            result[identifier] = definition
    return result


def strings(definition: dict[str, object], field: str) -> list[str]:
    value = definition.get(field)
    return value if isinstance(value, list) and all(isinstance(item, str) for item in value) else []


def check_references(values: list[str], available: set[str], kind: str, location: str, errors: list[str]) -> None:
    for value in values:
        if value not in available:
            errors.append(f"{location}: unknown {kind} '{value}'")


def providers(line: dict[str, object], stages: dict[str, dict[str, object]]) -> dict[str, dict[str, list[str]]]:
    """Return, for each Stage of a Line, the providers of each input Artifact."""
    line_inputs = strings(line, "input_artifacts")
    result: dict[str, dict[str, list[str]]] = {}
    for stage_id, stage in stages.items():
        result[stage_id] = {}
        for artifact_id in strings(stage, "input_artifacts"):
            found = [other_id for other_id, other in stages.items() if artifact_id in strings(other, "output_artifacts")]
            if artifact_id in line_inputs:
                found.append("line input")
            result[stage_id][artifact_id] = found
    return result


def has_cycle(stages: dict[str, dict[str, list[str]]]) -> bool:
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(stage_id: str) -> bool:
        if stage_id in visiting:
            return True
        if stage_id in visited:
            return False
        visiting.add(stage_id)
        for found in stages[stage_id].values():
            for provider in found:
                if provider in stages and visit(provider):
                    return True
        visiting.remove(stage_id)
        visited.add(stage_id)
        return False

    return any(visit(stage_id) for stage_id in stages)


def graph_lines(line: dict[str, object], stages: dict[str, dict[str, object]]) -> list[str]:
    """Return the inferred production graph of one Line."""
    line_stages = {stage_id: stages[stage_id] for stage_id in strings(line, "stages") if stage_id in stages}
    found_providers = providers(line, line_stages)
    width = max((len(stage_id) for stage_id in line_stages), default=0) + 2
    lines = [f"{line['id']} {line['version']}"]
    order = list(line_stages)
    for stage_id in order:
        names: list[str] = []
        for artifact_id, found in found_providers[stage_id].items():
            for provider in found:
                names.append(artifact_id if provider == "line input" else provider)
        ordered = sorted(set(names), key=lambda name: (order.index(name) if name in order else len(order), names.index(name)))
        lines.append(f"  {stage_id.ljust(width)}<- {', '.join(ordered)}")
    return lines


def check_version(root: Path, errors: list[str]) -> None:
    """Check that every place that states the repository version agrees.

    The repository has one version, in VERSION. The specification, the definitions, the tools and the
    documents share it.
    """
    version_file = root / "VERSION"
    if not version_file.is_file():
        errors.append("VERSION: missing")
        return
    version = version_file.read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        errors.append(f"VERSION: '{version}' is not MAJOR.MINOR.PATCH")
        return
    sources = (
        ("README.md", rf"^Version {re.escape(version)}\.", "states a different version"),
        ("spec/specification.md", rf"^Version: {re.escape(version)}$", "states a different version"),
    )
    for name, pattern, message in sources:
        path = root / name
        if not path.is_file() or not re.search(pattern, path.read_text(encoding="utf-8"), re.M):
            errors.append(f"{name}: {message} than VERSION '{version}'")
    changelog = root / "CHANGELOG.md"
    newest = re.search(r"^## (\S+)", changelog.read_text(encoding="utf-8"), re.M) if changelog.is_file() else None
    if not newest or newest.group(1) != version:
        errors.append(f"CHANGELOG.md: newest entry is not VERSION '{version}'")


Definitions = list[tuple[Path, dict[str, object]]]


def restrict_to_factory(
    factory_id: str, artifacts: Definitions, skills: Definitions, factories: Definitions, lines: Definitions, stages: Definitions
) -> tuple[Definitions, Definitions, Definitions, Definitions, Definitions] | None:
    """Keep one Factory and the Artifacts and Skills it refers to. Return None when the Factory does not exist."""
    own = [(path, definition) for path, definition in factories if definition.get("id") == factory_id]
    if not own:
        return None
    directory = own[0][0].parent
    own_lines = [(path, definition) for path, definition in lines if path.parent.parent == directory]
    own_stages = [(path, definition) for path, definition in stages if path.parent.parent == directory]
    artifact_ids = set(strings(own[0][1], "outputs"))
    for _, definition in own_lines + own_stages:
        for field in ("input_artifacts", "output_artifacts"):
            artifact_ids.update(strings(definition, field))
    skill_ids = {skill for _, stage in own_stages for skill in strings(stage, "skills")}
    return (
        [(path, definition) for path, definition in artifacts if definition.get("id") in artifact_ids],
        [(path, definition) for path, definition in skills if definition.get("id") in skill_ids],
        own,
        own_lines,
        own_stages,
    )


def validate(root: Path = ROOT, factory: str | None = None) -> list[str]:
    """Return repository invariant violations for *root*.

    With *factory*, validate only that Factory and the Artifacts and Skills it refers to. The version
    of Core is not checked in that mode.
    """
    errors: list[str] = []
    if factory is None and (root / "README.md").is_file():
        check_version(root, errors)
    artifacts = load_yaml_files(root, "reference/artifacts/**/artifact.yaml", errors)
    skills = load_yaml_files(root, "reference/skills/**/skill.yaml", errors)
    factories = load_yaml_files(root, "reference/factories/**/factory.yaml", errors)
    lines = load_yaml_files(root, "reference/factories/**/lines/*.yaml", errors)
    stages = load_yaml_files(root, "reference/factories/**/stages/*.yaml", errors)
    if factory is not None:
        restricted = restrict_to_factory(factory, artifacts, skills, factories, lines, stages)
        if restricted is None:
            return [f"Factory '{factory}': not found"]
        artifacts, skills, factories, lines, stages = restricted
    for definitions, schema in ((artifacts, "artifact"), (skills, "skill"), (factories, "factory"), (lines, "line"), (stages, "stage")):
        validate_shapes(root, definitions, schema, errors)
    for path, definition in artifacts:
        errors.extend(artifact_kind_errors(definition, str(path)))

    artifact_map = definition_map(artifacts, root, errors)
    skill_map = definition_map(skills, root, errors)
    factory_map = definition_map(factories, root, errors)
    line_map = definition_map(lines, root, errors)
    stage_map = definition_map(stages, root, errors)
    artifact_ids, skill_ids = set(artifact_map), set(skill_map)

    for factory_id, factory in factory_map.items():
        location = f"Factory '{factory_id}'"
        outputs, factory_lines = strings(factory, "outputs"), strings(factory, "lines")
        check_references(outputs, artifact_ids, "Artifact", location, errors)
        check_references(factory_lines, set(line_map), "Line", location, errors)
        produced_by_lines: set[str] = set()
        used_stages: set[str] = set()
        for line_id in factory_lines:
            if line_id in line_map:
                produced_by_lines.update(strings(line_map[line_id], "output_artifacts"))
                used_stages.update(strings(line_map[line_id], "stages"))
                for output in strings(line_map[line_id], "output_artifacts"):
                    if output not in outputs:
                        errors.append(f"{location}: Line '{line_id}' produces undeclared Artifact '{output}'")
        for output in outputs:
            if output not in produced_by_lines:
                errors.append(f"{location}: no Line produces output '{output}'")
        factory_dir = next((path.parent for path, definition in factories if definition.get("id") == factory_id), None)
        if factory_dir is not None:
            for path, stage in stages:
                if path.parent.parent == factory_dir and stage.get("id") not in used_stages:
                    errors.append(f"Stage '{stage.get('id')}': not used by any Line")

    factory_dirs = {path.parent: definition.get("id") for path, definition in factories}
    for kind, definitions in (("Line", lines), ("Stage", stages)):
        for path, definition in definitions:
            directory = path.parent.parent
            if directory not in factory_dirs:
                errors.append(f"{kind} '{definition.get('id')}': {relative(path, root)} is not inside a Factory directory with a factory.yaml")
    for path, line in lines:
        owner = factory_dirs.get(path.parent.parent)
        if owner in factory_map and line.get("id") not in strings(factory_map[owner], "lines"):
            errors.append(f"Line '{line.get('id')}': not listed by Factory '{owner}'")

    for line_id, line in line_map.items():
        location, line_stages = f"Line '{line_id}'", strings(line, "stages")
        check_references(strings(line, "input_artifacts"), artifact_ids, "Artifact", location, errors)
        check_references(strings(line, "output_artifacts"), artifact_ids, "Artifact", location, errors)
        check_references(line_stages, set(stage_map), "Stage", location, errors)
        line_stage_map = {stage_id: stage_map[stage_id] for stage_id in line_stages if stage_id in stage_map}
        produced: set[str] = set()
        consumed: set[str] = set()
        for stage in line_stage_map.values():
            produced.update(strings(stage, "output_artifacts"))
            consumed.update(strings(stage, "input_artifacts"))
        for output in strings(line, "output_artifacts"):
            if output not in produced:
                errors.append(f"{location}: no Stage produces output Artifact '{output}'")
        for artifact_id in strings(line, "input_artifacts"):
            if artifact_id not in consumed:
                errors.append(f"{location}: input '{artifact_id}' is not consumed")
        found_providers = providers(line, line_stage_map)
        for stage_id, by_artifact in found_providers.items():
            for artifact_id, found in by_artifact.items():
                if not found:
                    errors.append(
                        f"{location}: Stage '{stage_id}' input Artifact '{artifact_id}' "
                        "has no Line input or upstream producer"
                    )
                elif len(found) > 1:
                    errors.append(f"{location}: Stage '{stage_id}' input Artifact '{artifact_id}' has more than one provider")
        if has_cycle(found_providers):
            errors.append(f"{location}: Stage dependencies contain a cycle")

    for stage_id, stage in stage_map.items():
        location = f"Stage '{stage_id}'"
        check_references(strings(stage, "input_artifacts"), artifact_ids, "Artifact", location, errors)
        check_references(strings(stage, "output_artifacts"), artifact_ids, "Artifact", location, errors)
        check_references(strings(stage, "skills"), skill_ids, "Skill", location, errors)
        execution = stage.get("execution")
        if isinstance(execution, dict) and execution.get("mode") == "deterministic" and execution.get("executor", "logic") != "logic":
            errors.append(f"{location}: deterministic mode requires executor 'logic'")
    used_skills = {k for stage in stage_map.values() for k in strings(stage, "skills")}
    for skill_id in sorted(skill_ids - used_skills):
        errors.append(f"Skill '{skill_id}': not used by any Stage")
    for skill_id in skill_ids & set(stage_map):
        errors.append(f"Skill '{skill_id}': id collides with Stage '{skill_id}'")
    for path, skill in skills:
        implementation = skill.get("implementation")
        if not isinstance(implementation, dict):
            continue
        entrypoint = implementation.get("entrypoint")
        if isinstance(entrypoint, str) and not (path.parent / entrypoint).is_file():
            errors.append(f"{relative(path, root)}: missing implementation entrypoint '{entrypoint}'")
    return errors


def consumers_report(root: Path, artifact_id: str) -> list[str]:
    """Say who owns an Artifact, which Factory produces it and which Stages and Lines consume it.

    The owner is the Factory that produces the Artifact. If no Factory produces it, the owner is the only
    Factory that consumes it. If several Factories consume it and none produces it, the owner is undecided.
    """
    errors: list[str] = []
    artifacts = definition_map(load_yaml_files(root, "reference/artifacts/**/artifact.yaml", errors), root, errors)
    if artifact_id not in artifacts:
        raise ValueError(f"Artifact '{artifact_id}': not found")
    factory_of = {path.parent: definition.get("id") for path, definition in load_yaml_files(root, "reference/factories/**/factory.yaml", errors)}
    produced: list[str] = []
    consumed: list[str] = []
    line_inputs: list[str] = []
    for path, stage in load_yaml_files(root, "reference/factories/**/stages/*.yaml", errors):
        owner = f"{factory_of.get(path.parent.parent, '?')} {stage.get('id')}"
        if artifact_id in strings(stage, "output_artifacts"):
            produced.append(owner)
        if artifact_id in strings(stage, "input_artifacts"):
            consumed.append(owner)
    for path, line in load_yaml_files(root, "reference/factories/**/lines/*.yaml", errors):
        if artifact_id in strings(line, "input_artifacts"):
            line_inputs.append(f"{factory_of.get(path.parent.parent, '?')} {line.get('id')}")
    producers = sorted({entry.split(" ")[0] for entry in produced})
    consumers = sorted({entry.split(" ")[0] for entry in consumed + line_inputs})
    if len(producers) == 1:
        owner_text = f"{producers[0]} (the Factory that produces it)"
    elif len(producers) > 1:
        owner_text = "undecided (several Factories produce it)"
    elif len(consumers) == 1:
        owner_text = f"{consumers[0]} (the only Factory that consumes it)"
    elif consumers:
        owner_text = "undecided (several Factories consume it and none produces it)"
    else:
        owner_text = "none (no Factory uses it)"
    return [
        artifact_id,
        f"  owner: {owner_text}",
        f"  produced by: {', '.join(sorted(produced)) or 'no Stage'}",
        f"  consumed by: {', '.join(sorted(consumed)) or 'no Stage'}",
        f"  Line inputs: {', '.join(sorted(line_inputs)) or 'none'}",
    ]


def artifact_kind_errors(definition: object, label: str) -> list[str]:
    """`kind` and `subject` go together, and the subject is a required field of the content (DEF-053)."""
    if not isinstance(definition, dict) or ("kind" not in definition and "subject" not in definition):
        return []
    if "kind" not in definition or "subject" not in definition:
        return [f"{label}: kind and subject are declared together"]
    contract = definition.get("contract")
    required = contract.get("required_fields") if isinstance(contract, dict) else None
    if not isinstance(required, list) or definition["subject"] not in required:
        return [f"{label}: the subject '{definition['subject']}' is not in contract.required_fields"]
    return []


def validate_artifact_definition(path: Path) -> list[str]:
    """Validate one Artifact definition on its own, with no Factory, Line or Stage (DEF-050, DEF-051)."""
    try:
        definition = parse_yaml(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError) as error:
        return [f"{path.name}: cannot be read: {error}"]
    errors: list[str] = []
    schema = json.loads((ROOT / "spec" / "schemas" / "artifact.schema.json").read_text(encoding="utf-8"))
    validate_value(definition, schema, path.name, errors)
    errors.extend(artifact_kind_errors(definition, path.name))
    return errors


def option(arguments: list[str], name: str) -> str | None:
    if name not in arguments:
        return None
    index = arguments.index(name)
    if index + 1 >= len(arguments):
        raise SystemExit(f"{name} needs a value")
    return arguments[index + 1]


def main(argv: list[str] | None = None) -> int:
    arguments = list(sys.argv[1:] if argv is None else argv)
    root_option = option(arguments, "--root")
    root = Path(root_option).resolve() if root_option else ROOT
    artifact = option(arguments, "--artifact")
    if artifact is not None:
        errors = validate_artifact_definition(Path(artifact))
        if errors:
            print("Artifact definition validation failed:", file=sys.stderr)
            for error in errors:
                print(f"- {error}", file=sys.stderr)
            return 1
        print("Artifact definition validation passed.")
        return 0
    consumers = option(arguments, "--consumers")
    if consumers is not None:
        try:
            print("\n".join(consumers_report(root, consumers)))
        except ValueError as error:
            print(error, file=sys.stderr)
            return 1
        return 0
    factory = option(arguments, "--factory")
    errors = validate(root, factory)
    if errors:
        print("Definition validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    if "--graph" in arguments:
        stage_errors: list[str] = []
        stage_map = definition_map(load_yaml_files(root, "reference/factories/**/stages/*.yaml", stage_errors), root, stage_errors)
        factory_dirs = {path.parent: definition.get("id") for path, definition in load_yaml_files(root, "reference/factories/**/factory.yaml", stage_errors)}
        for path, line in load_yaml_files(root, "reference/factories/**/lines/*.yaml", stage_errors):
            if factory is None or factory_dirs.get(path.parent.parent) == factory:
                print("\n".join(graph_lines(line, stage_map)))
        return 0
    print("Definition validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
