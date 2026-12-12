# Contributing

The repository is a reference specification. Every change goes through one command.

```bash
python3 scripts/check.py
```

It validates the definitions, runs every test, and prints the results by validation level. A failure names what is missing or out of date. Run it before every commit. CI runs the same command.

## Rules

- Keep IDs stable. A renamed ID needs an explicit migration for every consumer.
- Use semantic versions for Factories, Lines, Stages, Skills and Artifact types. The rules are in [the specification](docs/specification.md#2-stage).
- Define an Artifact before a Line or Stage references it.
- Name a Stage as a production step and a Skill as a capability. They never share an id.
- Keep the repository a specification. Do not add runtime code, provider adapters or generated Artifact instances.
- Keep model and provider names out of Stage contracts.
- Every rule has one authoritative document, listed in the [documentation map](README.md#documentation-map). Link to it instead of restating it. A document says whether it is normative, a contract, explanatory or evidence.
- Numbers in documents come from `python3 scripts/report_validation.py --write`. Run it after changing definitions or tests, and do not edit the generated blocks by hand.
- Do not commit credentials, customer data, production traces or sensitive Artifacts. Report a vulnerability through [SECURITY.md](SECURITY.md).

## Playbooks

### Change a definition

Edit the Stage, Skill, Artifact, Line or Factory. Bump its version by the specification rules. If a Stage or Line changed, run `python3 scripts/validate_definitions.py --graph` and update the use case's `graph.md`. Run `python3 scripts/report_validation.py --write`, then `python3 scripts/check.py`.

### Add a use case

1. Read the [use case standard](docs/use-cases/README.md). Check [candidates.md](docs/use-cases/candidates.md) and remove the candidate when its Factory is complete.
2. Create `factories/<id>/` with `factory.yaml`, `lines/` and `stages/`. Add the Skills in `skills/` and the Artifact contracts in `artifacts/` that they need. Reuse an existing one only when its meaning is equal.
3. Copy [TEMPLATE.md](docs/use-cases/TEMPLATE.md) to `docs/use-cases/<id>.md` and fill the eleven sections.
4. Add `docs/use-cases/<id>/graph.md` with the output of `--graph` for the Lines of the Factory.
5. Add one scenario file per scenario in `docs/use-cases/<id>/scenarios/` and a scenario test `tests/use_cases/test_<id>_scenarios.py`. Copy the existing one.
6. Add a row to the use case table in the README.
7. Run `python3 scripts/report_validation.py --write` and `python3 scripts/check.py`. A missing part fails a test that names it.

### Change a scenario

Edit the file in `docs/use-cases/<id>/scenarios/`, keep its class honest (`representable`, `runtime-integration` or `outcome-evaluation`), and refer only to gaps that exist. Update the scenario table in the use case document. `check.py` verifies that the Lines, Artifacts and criteria it names exist and that its Artifacts can flow.

### Record a gap or a decision

Add the gap to the [gap register](docs/architecture/gap-register.md) with its evidence in the repository, its scope and its status. A candidate is not a confirmed limitation. Add a decision to [decisions.md](docs/architecture/decisions.md) with the alternatives rejected. Do not change the specification to fit one example.

### Change the specification

A change to a rule needs a confirmed gap, and usually two use cases. Change the specification, then the validator, the schemas and the fixture, and add a negative test for the rule. The examples in the specification must equal the fixture. Record the change in the changelog.

### Release

The repository has one version, in `VERSION`. In one commit, change `VERSION`, the version line of the README, the newest heading of `CHANGELOG.md` and the `Version:` line of the specification. The validator fails if they disagree. Then run `python3 scripts/report_validation.py --write` and `python3 scripts/check.py`, merge to `main`, tag `v<VERSION>`, push the tag and create a GitHub release with the changelog entry as notes. Never move or reuse a tag. Fix a mistake in a new patch version.
