# Contributing

## Definition rules

- Keep IDs stable. A renamed ID needs an explicit migration for every consumer.
- Use semantic versions for Factories, Lines, Stages, Skills, and Artifact types.
- Define an Artifact before a Line or Stage references it.
- Give every Stage an objective, output Artifacts, an execution mode, and acceptance criteria as an id and one sentence each. Declare input Artifacts instead of dependencies: the graph is inferred.
- Name a Stage as a production step and a Skill as a capability. They never share an id.
- Keep the repository a specification. Do not add runtime code, provider adapters, or generated Artifact instances.
- Keep model and provider names out of Stage contracts. Put runtime choices in an Operations implementation or its configuration.
- Add or update a test when a change affects a contract, reference, dependency, or acceptance criterion.

## Documentation

Every rule has one authoritative document, listed in the documentation map in the [README](README.md#documentation-map). Link to it instead of restating it. Normative rules belong in the specification. A document says whether it is normative, a contract, explanatory or evidence. Numbers in documents come from `python3 scripts/report_validation.py --write`: run it after changing definitions or tests, and do not edit the generated blocks by hand.

## Use cases

A use case is a complete Factory plus a document. Follow the [use case standard](docs/use-cases/README.md). Do not add an incomplete Factory to `factories/`. Record a limitation you find in the [gap register](docs/architecture/gap-register.md) with its evidence, and do not change the specification to fit one example.

## Versions and releases

The repository has one version, in `VERSION`. The specification, definitions, tooling and docs share it. Change `VERSION`, the `README.md` version line, the newest `CHANGELOG.md` heading and the `Version:` line in `docs/specification.md` in the same commit. The validator fails if they disagree.

To release: run `python3 scripts/report_validation.py --write`, merge to `main`, tag `v<VERSION>`, push the tag, and create a GitHub release with the changelog entry as notes. Never move or reuse a tag. Fix a mistake in a new patch version.

## Validate a change

Run both commands before opening a pull request.

```bash
python3 scripts/validate_definitions.py
python3 -m unittest discover -s tests -v
```

Do not commit credentials, customer data, production traces, or sensitive Artifacts. Report a vulnerability through the process in [SECURITY.md](SECURITY.md).
