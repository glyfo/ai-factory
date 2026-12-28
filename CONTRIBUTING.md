# Contributing

The repository is a reference specification. Every change goes through one command.

```bash
python3 conformance/check.py
```

It validates the definitions, runs every test, and prints the results by validation level. A failure names what is missing or out of date. Run it before every commit. CI runs the same command.

## Rules

- Keep IDs stable. A renamed ID needs an explicit migration for every consumer.
- Use semantic versions for Factories, Lines, Stages, Skills and Artifact types. The rules are in [the specification](spec/specification.md#stage).
- Define an Artifact before a Line or Stage references it.
- Name a Stage as a production step and a Skill as a capability. The rule is in [the specification](spec/specification.md#stage-and-skill).
- Keep the repository a specification. Do not add runtime code, provider adapters or generated Artifact instances.
- Keep model and provider names out of Stage contracts.
- Every rule has one authoritative document, listed in the [documentation map](README.md#documentation-map). Link to it instead of restating it. A document says whether it is normative, a contract, explanatory or evidence.
- Numbers in documents come from `python3 conformance/report_validation.py --write`. Run it after changing definitions or tests, and do not edit the generated blocks by hand.
- Do not commit credentials, customer data, production traces or sensitive Artifacts. Report a vulnerability through [SECURITY.md](SECURITY.md).

## Playbooks

### Change a definition

Edit the Stage, Skill, Artifact, Line or Factory. Bump its version by the specification rules, and the version of the Factory. `VERSION` does not change. If a Stage or Line changed, run `python3 conformance/validate_definitions.py --factory <id> --graph` and read the graph. Before changing an Artifact, run `python3 conformance/validate_definitions.py --consumers <artifact>` to see its owner and everything that consumes it. Run `python3 conformance/report_validation.py --write`, then `python3 conformance/check.py`.

### Change the specification

A change to a requirement SHOULD be supported by what Factories defined in this format show. Give the requirement an identifier in [the specification](spec/specification.md), add it to [traceability.md](conformance/traceability.md) with the test that verifies it, then change the validator, the schemas and the fixture, and add a negative test for it. The examples in the specification must equal the fixture, and `check.py` fails when a requirement is not traced or names a test that does not exist. A retired identifier is never reused. Record the change in the changelog.

### Release of Core

Only a change to Core is released. Follow the rules in [Versions and releases](#versions-and-releases). Run `python3 conformance/report_validation.py --write` and `python3 conformance/check.py`, then merge to `main`, tag, push the tag and create the GitHub release with the changelog entry as notes.

## Versions and releases

- `VERSION` is the version of AI Factory Core: the specification, the conformance framework and the documents of the repository. It is `MAJOR.MINOR.PATCH`. There is no separate specification version, and no file name carries a version.
- The version agrees across `VERSION`, a line `Version <VERSION>.` near the top of `README.md`, the newest `## <version>` heading of `CHANGELOG.md` and the `Version:` line of the specification. The validator rejects a repository where any of them disagree.
- A Factory has its own version, in its `factory.yaml`, and so do its Lines, Stages, Skills and Artifacts. A change inside `reference/` changes only the example it touches. It does not change `VERSION` and it is not a release. Factories are used from `main`.
- A change to anything outside `reference/` is a change to Core and changes `VERSION` in the same commit.
- A release is a tag `v<VERSION>` on `main` and a GitHub release with the changelog entry as notes, made only when the validation passes. A tag is never moved or reused, and a mistake is fixed in a new patch version.
- While the major version is 0, any change may be a patch version. From 1.0.0, a change to a requirement is a minor or major version, and documentation and tooling fixes are patch versions.
