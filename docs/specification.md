# AI Factory Core Specification

Version: 0.7.7

Repository: `glyfo/ai-factory`. This is the only specification file. It always describes the version in `VERSION`.

This is the normative specification of AI Factory Core. It describes the definition format that every AI Factory uses. The definition format was introduced in 0.7.1 and has not changed since. Versions 0.7.5 and 0.7.6 changed no schema: 0.7.5 added validator rules (§6) and 0.7.6 consolidated the documentation. `CHANGELOG.md` lists the changes between versions. The repository contains the specification, schemas, a read-only validator, tests and reference use cases. The examples in this document are the conformance fixture in `tests/fixtures/example/`, and a test keeps them equal. The use cases are real Factories in `factories/` (§10).

## 0. Conventions

1. Definitions stay inside the YAML subset the validator parses: mappings, string scalars, lists of strings. No lists of mappings, inline collections, block scalars or inline comments. An empty list cannot be written, so omit the field instead. A string value must not start and end with a double quote.
2. The repository stays dependency-free.
3. Documentation is written in English, in the repository's existing style, without em dashes.
4. `python3 scripts/validate_definitions.py` and `python3 -m unittest discover -s tests -v` must pass.

## 1. Entities

This document is normative for the Factory Definition model, which has five entities: Factory, Line, Stage, Skill, Artifact. The Factory Operations model (`docs/operations.md`, `docs/stage-contract.md`, `docs/observability.md`) and the Factory Business Output model (`docs/business-output.md`) are described in `docs/core-domain.md`. Runs, attempts, evidence and traces are Operations records, not entities. Business output adds no entity or field: results are Artifacts.

| Entity | File | Id pattern |
| --- | --- | --- |
| Factory | `factories/<factory>/factory.yaml` | `^[a-z][a-z0-9-]*$` |
| Line | `factories/<factory>/lines/<line-id>.yaml` | `^[a-z][a-z0-9-]*$` |
| Stage | `factories/<factory>/stages/<stage-id>.yaml` | `^[a-z][a-z0-9.]*$` |
| Skill | `skills/<group>/<skill-id>/skill.yaml` and `SKILL.md` | `^[a-z][a-z0-9.]*$` |
| Artifact | `artifacts/<artifact-id>/artifact.yaml` | `^[a-z][a-z0-9-]*$` |

Every definition has a semantic `version`. Ids are unique across the repository for each entity.

## 2. Stage

One file per Stage.

```yaml
id: plan.review
version: 1.0.0
objective: Record the approval of a plan by a reviewing role.

input_artifacts:
  - plan

output_artifacts:
  - approved-plan

execution:
  mode: guided
  executor: human

acceptance:
  decision-recorded: The decision on the plan is recorded with the reviewing role.
```

| Field | Required | Meaning |
| --- | --- | --- |
| `id` | yes | Production step name. |
| `version` | yes | Semver. |
| `objective` | yes | The transformation, in one sentence. |
| `input_artifacts` | no | Artifact ids consumed. Omit when none. |
| `output_artifacts` | yes | Artifact ids produced. At least one. |
| `skills` | no | Skill ids the Stage uses. Omit when none. |
| `execution.mode` | yes | `exploratory`, `adaptive`, `guided` or `deterministic`. |
| `execution.executor` | no | `logic`, `agent` or `human`. |
| `acceptance` | yes | Mapping of criterion id to one sentence. At least one entry. |

Rules:

- Criterion ids match `^[a-z][a-z0-9-]*$` and are unique within the Stage. The id is what Operations records. The sentence is what a person, model or script evaluates. A sentence is one line and starts with a capital letter.
- Every output is always validated against its Artifact contract. Do not write that as a criterion.
- **Contract:** `objective`, `input_artifacts`, `output_artifacts`, `acceptance`. **Guidance:** `skills`, `execution`.
- **Versioning:** a contract change that can break a consumer or reject a previously accepted result is major. A guidance change, or a new criterion that previously accepted results still pass, is minor. Wording only is patch. A change to the definition file format is covered by the repository version, not by definition versions.
- `execution.executor: human` marks a human gate, as described in `docs/stage-contract.md`.
- If `execution.mode` is `deterministic` and `executor` is set, `executor` must be `logic`.
- Not in the schema: `inputs`, `outputs`, `depends_on`, `when`. `model`, `fallback`, `verification` and a structured `when` are proposals in `docs/stage-contract.md`.

## 3. Line

One file per Line.

```yaml
id: document-to-package
version: 1.0.0

input_artifacts:
  - source-document
  - style-guide

output_artifacts:
  - package

stages:
  - brief.extract
  - plan.design
  - plan.review
  - package.build
```

A Line declares what it receives, what it delivers and which Stages take part. It declares no edges.

A Stage runs after the Stage that produces each of its input Artifacts. Order and parallelism follow from the Artifacts. If a Stage must run after another without consuming anything from it, an Artifact is missing.

`python3 scripts/validate_definitions.py --graph` prints the inferred graph of every Line. `--root <path>` validates another repository layout, such as the fixture. Expected output for the fixture Line:

```text
document-to-package 1.0.0
  brief.extract  <- source-document
  plan.design    <- brief.extract, style-guide
  plan.review    <- plan.design
  package.build  <- brief.extract, plan.review
```

Each line lists the providers of the Stage's inputs, without repeats: Stages first, in Line order, then Line inputs. Stage names are padded to the longest Stage name plus two spaces. If validation has errors, `--graph` prints them and exits with status 1 without printing a graph. Without `--graph` the script prints `Definition validation passed.`.

A Line cannot receive and produce the same Artifact type, because consumers would have two providers. Model a new version of a received Artifact as a distinct type.

## 4. Factory

A Factory declares an `id`, `name`, `version`, `purpose`, the `outputs` Artifact ids it produces and the `lines` it contains. Every Factory output is produced by one of its Lines. Every Line output is declared in its Factory.

## 5. Stage and Skill

| | Stage | Skill |
| --- | --- | --- |
| Answers | **What** transformation happens and what is accepted. | **How** to do a kind of work well. |
| Owns | Objective, Artifacts in and out, acceptance. | Instructions, knowledge, examples, code. |
| Knows | The Artifacts it consumes and produces. | A technique. Never which Line, Stage or Artifact uses it. |
| Named as | A production step: `package.build`. | A capability: `outline.structure`. |

Test: *if it is replaced, does the accepted output of the Line change?* Yes: Stage. No: Skill.

A Skill never declares Artifacts or acceptance. A Skill that only restates a Stage objective is not a Skill: delete it, and let its Stage list no Skill or a real capability. A Skill id never equals a Stage id.

A Skill has `id`, `version`, `description` and `implementation` with a `type` (`instructional`, `executable` or `hybrid`) and an `entrypoint` file that exists next to `skill.yaml`. This repository contains no executable code; a Skill here is instructions.

## 6. Validator

| Rule | Error |
| --- | --- |
| Definitions match their schema. Unknown fields are rejected. | `unsupported field` |
| Every Artifact, Skill, Stage and Line reference resolves. | `unknown <kind>` |
| Each Stage input has a provider in its Line: a Line input or a Stage of the Line. | `Line '<id>': Stage '<stage>' input Artifact '<artifact>' has no Line input or upstream producer` |
| Each Stage input has exactly one provider. | `Line '<id>': Stage '<stage>' input Artifact '<artifact>' has more than one provider` |
| The inferred graph is acyclic. | `Line '<id>': Stage dependencies contain a cycle` |
| Every Line input is consumed by a Stage of the Line. | `Line '<id>': input '<artifact>' is not consumed` |
| Every Line output is produced by a Stage of the Line. | `Line '<id>': no Stage produces output Artifact '<artifact>'` |
| Every Factory output is produced by one of its Lines. | `Factory '<id>': no Line produces output '<artifact>'` |
| Every Line output is declared by its Factory. | `Factory '<id>': Line '<line>' produces undeclared Artifact '<artifact>'` |
| Every Stage file is used by a Line of its Factory. | `Stage '<id>': not used by any Line` |
| Stage and Skill ids never collide. | `Skill '<id>': id collides with Stage '<id>'` |
| `deterministic` with an executor requires `logic`. | `Stage '<id>': deterministic mode requires executor 'logic'` |
| Every Skill entrypoint exists. | `missing implementation entrypoint` |
| Every Line is listed by the Factory in its directory. | `Line '<id>': not listed by Factory '<id>'` |
| Every Stage and Line is inside a directory that holds a `factory.yaml`. | `is not inside a Factory directory with a factory.yaml` |
| Every Skill and every Artifact is used by a Stage. | `Skill '<id>': not used by any Stage`, `Artifact '<id>': not used by any Stage` |
| `VERSION`, `README.md`, `CHANGELOG.md` and this document agree (§9). | `states a different version`, `newest entry` |

A repository with no Factory is valid. Every Factory under `factories/` is validated by the same rules, with no exception for a use case.

## 7. Deferred: cardinality

Not implemented in this version, because no definition needs a collection. When a Line needs per-element execution (for example, one clip per scene with independent retries), adopt cardinality: an Artifact reference ending in `[]` is an ordered collection; a Stage that declares an input as one and receives a collection runs once per element, and its outputs are collected in order. At most one input can trigger repetition, a repeated Stage cannot declare collection outputs, an empty collection fails the Stage, and each execution has its own attempts and acceptance. Also open: a Stage cannot appear twice in one Line. Both are listed in `docs/core-domain.md`.

## 8. Scope

The repository is a reference specification, not a runtime. It contains definitions' schemas, a read-only validator, tests and documentation. It never contains orchestration, adapters, executables, generated Artifact instances or provider configuration. A use case is a complete Factory plus a document. It validates with the same rules and adds no entity, field or rule.

## 9. Repository version

The repository has one version. The specification, the definitions, the tooling and the documentation share it. There is no separate "format version", and no file name carries a version.

- `VERSION` holds the version, as `MAJOR.MINOR.PATCH`. It is the single source of truth.
- `README.md` states `Version <VERSION>.` near the top.
- The newest `## <version>` heading in `CHANGELOG.md` equals `VERSION`.
- This document has a line `Version: <VERSION>`.
- The validator rejects a repository where any of these disagree.
- A release is a tag `v<VERSION>` on `main`, a GitHub release with the changelog entry as notes, and nothing else. Never move or reuse a tag.
- Bump the version in the same commit as the change that needs it. Format changes are minor, documentation and tooling fixes are patch.

## 10. Use cases

A use case is a complete Factory in `factories/<id>/`, the Skills and Artifacts it references, a document in `docs/use-cases/` and scenarios that tests check. The standard is in `docs/use-cases/README.md` and the starting point in `docs/use-cases/TEMPLATE.md`. A Factory is a complete use case only when it has its document, graph, scenarios and scenario test, and tests check that. The first use case is the Web Factory. Candidates are listed in `docs/use-cases/candidates.md`, and an incomplete Factory is never added to `factories/`.

A Factory is defined by the business value it produces, not by the technology it uses. Business value is documented, never a field.

Five kinds of validation are kept apart. Their names and order are the same in every document.

| Validation | Purpose | Where |
| --- | --- | --- |
| Specification conformance | Universal rules, independent of real use cases. | `tests/fixtures/example/` |
| Factory conformance | Every complete Factory passes the same validator. | `tests/test_factories.py` |
| Scenario representability | A scenario is representable: its Lines, Artifacts and criteria exist and its Artifacts can flow. | `tests/use_cases/` |
| Runtime integration | Real execution and external effects. | Outside this repository |
| Business outcome evaluation | Observed business results. | Outside this repository |

A scenario that needs execution or observations is never reported as passed. Scenario files classify themselves as `representable`, `runtime-integration` or `outcome-evaluation`. Results are reported by validation level, and the size of a use case is reported apart from the size of the architecture (`docs/architecture/validation-report.md`, generated by `scripts/report_validation.py`). A limitation that a use case exposes is recorded in `docs/architecture/gap-register.md` with its evidence. A Factory definition is not invalid because no runtime implements it yet.

## 11. Conformance

- Validation and tests pass.
- Every Factory under `factories/` passes the validator, and its graphs in `docs/use-cases/<id>/graph.md` equal the `--graph` output.
- Every scenario names Lines, Artifacts and criteria that exist, and every gap it cites is in the register.
- The metrics in the documents equal the metrics computed from the definitions and the tests, and each rule has one authoritative document (`tests/test_documentation.py`).
- The examples in §2 and §3 equal the fixture files, and the graph in §3 equals the `--graph` output for the fixture. Tests check this.
- No definition uses `inputs`, `outputs`, `depends_on` or `when`.
- No Stage and Skill share an id. No Stage file is unused.
- Every acceptance entry is an id with one sentence.
- `requirements.txt` declares no dependencies.
- The version agrees across `VERSION`, `README.md`, `CHANGELOG.md` and this document.
