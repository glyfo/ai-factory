# AI Factory Core Specification

Version: 0.7.7

Status: working specification. Sections marked normative define requirements. Sections marked informative explain them.

Repository: `glyfo/ai-factory`. The repository has one version, in `VERSION`. This specification, the definitions, the tools and the documents share it.

## Abstract

AI Factory Core is the architecture that every AI Factory is defined with. An AI Factory, such as GTM, Media, Marketing, Web or Software, declares what a business wants produced as a Factory made of Lines, Stages, Skills and Artifacts. This specification defines the Factory Definition model and its file format, the validation rules that check it, the requirements an implementation must meet to execute Factories, and the way business meaning is related to production. It defines no engine. An engine implements it.

## 1. Introduction

Informative.

### Purpose

To give every AI Factory one common, verifiable definition, so that Factories built for different business domains can be validated, compared and run by any conforming engine.

### Scope

In scope: the five entities and their file format, the validation rules, the Operations contract requirements, the Business Output model rules, the conformance classes and the repository version rule.

Out of scope: a runtime, an engine, orchestration, model adapters, storage, provider configuration, and any business domain. A concept that belongs to one domain is an Artifact contract of that domain's Factory. It is not part of Core.

### How to read this document

Each section says whether it is normative or informative. A normative statement has an identifier such as `DEF-010` and uses MUST, MUST NOT, SHOULD or MAY. Annex A lists every requirement with how it is verified. The models are explained in [models.md](models.md). The Operations contract is detailed in [operations.md](operations.md) and the Business Output model in [business-output.md](business-output.md).

## 2. Conventions and terminology

Normative.

### Requirement language

The words MUST, MUST NOT, SHOULD and MAY are used as in RFC 2119. A requirement identifier is an area and a number: DEF (Factory Definition), VAL (validation), OPS (Factory Operations), BIZ (Business Output), UC (use cases), VER (versioning), CONF (conformance).

### Formatting conventions

**DEF-004** Definitions MUST stay inside the YAML subset the validator parses: mappings, string scalars and lists of strings. They MUST NOT use lists of mappings, inline collections, block scalars or inline comments. An empty list cannot be written, so the field is omitted instead. A string value MUST NOT start and end with a double quote.

### Terms

| Term | Meaning |
| --- | --- |
| AI Factory Core | The architecture that all AI Factories are defined with: the Factory Definition, Factory Operations and Factory Business Output models, the definition format, and the conformance framework. This specification. |
| AI Factory | A production system defined with Core: a Factory with its Lines, Stages, Skills and Artifacts, for example GTM, Media, Marketing, Web or Software. |
| Reference Factory | An AI Factory in this repository that applies Core to a business domain, to show that Core applies. It is evidence for Core and not part of Core. |
| Engine | Software and people that execute AI Factories under the Operations contract. Also called an implementation. Core does not include one. |
| Definition | A Factory, Line, Stage, Skill or Artifact type, described in a file. |
| Run | The operational record of one execution of a versioned Line. An Operations record, not a definition. |

## 3. Architecture

Informative.

Core has three models. The Factory Definition model describes the reusable structure and contracts of production. The Factory Operations model describes the responsibilities and contracts that govern execution. The Factory Business Output model relates business purpose, produced Artifacts, business acceptance and observed outcomes. This specification is normative for the Definition model (§5), states requirements for the Operations contract (§7) and for the Business Output model (§8), and is not a model of any engine. [models.md](models.md) describes the models, the lifecycle responsibilities and the repository areas.

## 4. Conformance

Normative.

### Conformance classes

| Class | What conforms | Requirements |
| --- | --- | --- |
| Definition set | Factories, Skills and Artifacts described as definitions. | §5 and §6 |
| Reference Factory | A Factory of this repository, as a complete use case. | §5, §6 and §9 |
| Engine | An implementation that executes Factories. | §7 |

**CONF-001** A definition set conforms when it satisfies the Factory Definition model (§5) and passes the validation rules (§6) with no exception for any Factory.

**CONF-002** A Reference Factory conforms when it also satisfies the use case requirements (§9).

**CONF-003** An engine conforms when it satisfies the Operations requirements (§7). This repository has no engine and no conformance suite for engines, so no engine is verified here.

### Validation levels

**CONF-004** Results MUST be reported by validation level, and a level that was not executed MUST be reported as not executed. Five kinds of validation are kept apart. Their names and order are the same in every document.

| Validation | Purpose | Where |
| --- | --- | --- |
| Specification conformance | Universal rules, independent of real use cases. | `conformance/tests/fixtures/example/` |
| Factory conformance | Every complete Factory passes the same validator. | `conformance/tests/test_factories.py` |
| Scenario representability | A scenario is representable: its Lines, Artifacts and criteria exist and its Artifacts can flow. | `conformance/tests/use_cases/` |
| Runtime integration | Real execution and external effects. | Outside this repository |
| Business outcome evaluation | Observed business results. | Outside this repository |

A Factory definition is not invalid because no engine implements it yet.

## 5. Factory Definition model

Normative.

### Entities

The model has five entities: Factory, Line, Stage, Skill and Artifact. Runs, attempts, evidence and traces are Operations records, and business output adds no entity.

| Entity | File | Id pattern |
| --- | --- | --- |
| Factory | `reference/factories/<factory>/factory.yaml` | `^[a-z][a-z0-9-]*$` |
| Line | `reference/factories/<factory>/lines/<line-id>.yaml` | `^[a-z][a-z0-9-]*$` |
| Stage | `reference/factories/<factory>/stages/<stage-id>.yaml` | `^[a-z][a-z0-9.]*$` |
| Skill | `reference/skills/<group>/<skill-id>/skill.yaml` and `SKILL.md` | `^[a-z][a-z0-9.]*$` |
| Artifact | `reference/artifacts/<artifact-id>/artifact.yaml` | `^[a-z][a-z0-9-]*$` |

**DEF-001** A definition MUST be one of the five entities. A concept of a business domain, such as a page, a campaign or a brand, MUST be an Artifact contract and MUST NOT be added as an entity or as a schema field.

**DEF-002** Every definition MUST have an id that matches the pattern of its entity, and ids MUST be unique for each entity.

**DEF-003** Every definition MUST have a semantic `version`.

### Stage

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

**DEF-010** A Stage MUST have the required fields above, and MUST NOT have any other field. `inputs`, `outputs`, `depends_on` and `when` are not Stage fields. `model`, `fallback`, `verification` and a structured `when` are proposals in [stage-contract.md](stage-contract.md) and are not in the schema.

**DEF-011** Acceptance MUST be a mapping of criterion id to one sentence. Criterion ids MUST match `^[a-z][a-z0-9-]*$` and be unique within the Stage. The id is what Operations records. The sentence is what a person, model or script evaluates, and it is one line that starts with a capital letter.

**DEF-012** Every output MUST be validated against its Artifact contract, so that validation is not written as an acceptance criterion.

**DEF-013** `execution.executor` MUST be `logic`, `agent` or `human`. `execution.executor: human` marks a human gate, described in [stage-contract.md](stage-contract.md).

**DEF-014** If `execution.mode` is `deterministic` and `executor` is set, `executor` MUST be `logic`.

**DEF-015** The Stage contract is `objective`, `input_artifacts`, `output_artifacts` and `acceptance`, and consumers depend on it. The guidance is `skills` and `execution`, and an implementation MAY change it while it meets the contract.

**DEF-016** A contract change that can break a consumer or reject a previously accepted result MUST be a major version. A guidance change, or a new criterion that previously accepted results still pass, SHOULD be a minor version. A wording change is a patch.

### Line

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

**DEF-020** A Line MUST declare `input_artifacts`, `output_artifacts` and `stages`. It declares what it receives, what it delivers and which Stages take part.

**DEF-021** A Line MUST NOT declare edges. A Stage runs after the Stage that produces each of its input Artifacts. Order and parallelism follow from the Artifacts. If a Stage must run after another without consuming anything from it, an Artifact is missing.

**DEF-022** A Line MUST NOT receive and produce the same Artifact type, because consumers would have two providers. A new version of a received Artifact is modeled as a distinct type.

`python3 conformance/validate_definitions.py --graph` prints the inferred graph of every Line. `--root <path>` validates another repository layout, such as the fixture. Expected output for the fixture Line:

```text
document-to-package 1.0.0
  brief.extract  <- source-document
  plan.design    <- brief.extract, style-guide
  plan.review    <- plan.design
  package.build  <- brief.extract, plan.review
```

Each line lists the providers of the Stage's inputs, without repeats: Stages first, in Line order, then Line inputs. Stage names are padded to the longest Stage name plus two spaces. If validation has errors, `--graph` prints them and exits with status 1 without printing a graph. Without `--graph` the script prints `Definition validation passed.`.

### Factory

**DEF-030** A Factory MUST declare an `id`, `name`, `version`, `purpose`, the `outputs` Artifact ids it produces and the `lines` it contains. Its purpose states the business value it is meant to produce, not the technology it uses.

**DEF-031** Every Factory output MUST be produced by one of its Lines, and every Line output MUST be declared by its Factory.

### Skill

**DEF-040** A Skill MUST have `id`, `version`, `description` and `implementation`, and the implementation MUST have a `type` (`instructional`, `executable` or `hybrid`) and an `entrypoint` file that exists next to `skill.yaml`. A Skill in this repository is instructions and contains no executable code.

**DEF-041** A Skill MUST NOT declare Artifacts or acceptance.

### Artifact

**DEF-050** An Artifact type MUST have `id`, `version`, `description`, `format` and `contract`.

### Stage and Skill

| | Stage | Skill |
| --- | --- | --- |
| Answers | **What** transformation happens and what is accepted. | **How** to do a kind of work well. |
| Owns | Objective, Artifacts in and out, acceptance. | Instructions, knowledge, examples, code. |
| Knows | The Artifacts it consumes and produces. | A technique. Never which Line, Stage or Artifact uses it. |
| Named as | A production step: `package.build`. | A capability: `outline.structure`. |

Test: *if it is replaced, does the accepted output of the Line change?* Yes: Stage. No: Skill.

**DEF-042** A Skill id MUST NOT equal a Stage id. A Skill that only restates a Stage objective is not a Skill and SHOULD be deleted.

## 6. Validation rules

Normative. A validator MUST implement every rule and report the error shown.

| ID | Rule | Error | Verified by |
| --- | --- | --- | --- |
| VAL-001 | Definitions match their schema. Unknown fields are rejected. | `unsupported field` | `test_validator_rejects_removed_stage_fields` |
| VAL-002 | Every Artifact, Skill, Stage and Line reference resolves. | `unknown <kind>` | `test_validator_rejects_an_unknown_stage_in_a_line` |
| VAL-003 | Each Stage input has a provider in its Line: a Line input or a Stage of the Line. | `Line '<id>': Stage '<stage>' input Artifact '<artifact>' has no Line input or upstream producer` | `test_validator_rejects_a_stage_input_without_an_upstream_producer` |
| VAL-004 | Each Stage input has exactly one provider. | `Line '<id>': Stage '<stage>' input Artifact '<artifact>' has more than one provider` | `test_validator_rejects_an_input_with_two_providers` |
| VAL-005 | The inferred graph is acyclic. | `Line '<id>': Stage dependencies contain a cycle` | `test_validator_rejects_a_stage_cycle` |
| VAL-006 | Every Line input is consumed by a Stage of the Line. | `Line '<id>': input '<artifact>' is not consumed` | `test_validator_rejects_an_unconsumed_line_input` |
| VAL-007 | Every Line output is produced by a Stage of the Line. | `Line '<id>': no Stage produces output Artifact '<artifact>'` | `test_validator_rejects_a_line_output_no_stage_produces` |
| VAL-008 | Every Factory output is produced by one of its Lines. | `Factory '<id>': no Line produces output '<artifact>'` | `test_validator_rejects_a_factory_output_no_line_produces` |
| VAL-009 | Every Line output is declared by its Factory. | `Factory '<id>': Line '<line>' produces undeclared Artifact '<artifact>'` | `test_validator_rejects_an_undeclared_line_output` |
| VAL-010 | Every Stage file is used by a Line of its Factory. | `Stage '<id>': not used by any Line` | `test_validator_rejects_a_stage_no_line_uses` |
| VAL-011 | Stage and Skill ids never collide. | `Skill '<id>': id collides with Stage '<id>'` | `test_validator_rejects_a_skill_that_shares_a_stage_id` |
| VAL-012 | `deterministic` with an executor requires `logic`. | `Stage '<id>': deterministic mode requires executor 'logic'` | `test_validator_rejects_an_executor_that_conflicts_with_deterministic_mode` |
| VAL-013 | Every Skill entrypoint exists. | `missing implementation entrypoint` | `test_validator_rejects_a_missing_skill_entrypoint` |
| VAL-014 | Every Line is listed by the Factory in its directory. | `Line '<id>': not listed by Factory '<id>'` | `test_validator_rejects_a_line_its_factory_does_not_list` |
| VAL-015 | Every Stage and Line is inside a directory that holds a `factory.yaml`. | `is not inside a Factory directory with a factory.yaml` | `test_validator_rejects_a_stage_outside_a_factory_directory` |
| VAL-016 | Every Skill and every Artifact is used by a Stage. | `Skill '<id>': not used by any Stage`, `Artifact '<id>': not used by any Stage` | `test_validator_rejects_a_skill_and_an_artifact_no_stage_uses` |
| VAL-017 | Ids are unique and match their pattern, and versions are semantic. | `duplicate ID`, `does not match required pattern` | `test_validator_rejects_a_duplicate_id`, `test_validator_rejects_an_id_that_breaks_its_pattern`, `test_validator_rejects_an_invalid_version` |
| VAL-018 | `VERSION`, `README.md`, `CHANGELOG.md` and this document agree (§10). | `states a different version`, `newest entry` | `test_validator_rejects_a_version_that_disagrees_across_files` |

A repository with no Factory is valid. Every Factory under `reference/factories/` is validated by the same rules, with no exception for a use case.

## 7. Factory Operations contract

Normative for engines. [operations.md](operations.md) gives the record formats and examples, [stage-contract.md](stage-contract.md) the executors and gates, and [observability.md](observability.md) the records and views.

**OPS-001** A Run MUST be the record of one execution of a versioned Line. Its status MUST be `requested`, `running`, `done` or `failed`, and `done` and `failed` are the only terminal states.

**OPS-002** A Run that needs a person MUST remain `running`. It MAY carry a `wait_reason`.

**OPS-003** A Stage execution MUST move from `pending` to `running`, then to `done` or `failed`. A Stage definition has no state. An unsuccessful attempt MAY retry while the recovery policy permits it, and every attempt MUST be recorded.

**OPS-004** A Run MUST become `done` only when every required Stage execution is `done` and a required release decision approves. It MUST become `failed` when a required Stage execution cannot recover or the release decision rejects.

**OPS-005** Only Operations decides whether a Run or a Stage execution continues, retries, completes or fails. A Skill, an executor and an evaluator MUST NOT decide.

**OPS-006** Operations MUST NOT change an approved definition during a Run.

**OPS-007** An Artifact instance MUST conform to `spec/schemas/artifact-instance.schema.json`, and MUST be stored with an immutable location or a content digest.

**OPS-008** Stages MUST exchange Artifact instance references and MUST NOT exchange content.

**OPS-009** A consumer MUST accept an instance only when its type, contract version and validation status meet the consumer's requirements. A producer MUST retain provenance and validation status.

**OPS-010** An evidence record MUST conform to `spec/schemas/evidence.schema.json`. Evidence that a Stage produces is an Artifact, and evidence that Operations records is an Operations record.

**OPS-011** A human gate decides the result of its own Stage, and Operations decides whether the Run continues.

**OPS-012** Operations records are append-only. A correction MUST be a new record.

## 8. Factory Business Output

Normative for the rules below, and otherwise informative. [business-output.md](business-output.md) explains the model.

**BIZ-001** Business purpose, deliverables, business acceptance and observed outcomes MUST NOT be represented by a new entity, schema field or validator rule. A materialized result is an Artifact.

**BIZ-002** A document MUST say whether a statement is specified, implemented or observed, and MUST NOT present a specified capability as implemented or an intended value as an observed outcome.

**BIZ-003** A production result MUST NOT declare a business outcome achieved. Outcomes enter a later Run as observations.

## 9. Reference Factories and use cases

Normative for this repository. The standard is in [use-cases/README.md](../reference/use-cases/README.md) and the starting point in [use-cases/TEMPLATE.md](../reference/use-cases/TEMPLATE.md).

**UC-001** A Factory MUST be a complete use case: its document, its graph document, its scenarios and its scenario test. An incomplete Factory MUST NOT be added to `reference/factories/`, and candidates are listed in `reference/use-cases/candidates.md`.

**UC-002** A use case document MUST follow the template sections, in order, and open with its own metrics, which are generated from the definitions.

**UC-003** A scenario MUST name Lines, Artifacts and acceptance criteria that exist, and MUST classify itself as `representable`, `runtime-integration` or `outcome-evaluation`. A scenario that needs execution or observations MUST NOT be reported as passed.

**UC-004** The README MUST list every Factory in its use case table.

**UC-005** Metrics in documents MUST be generated by `conformance/report_validation.py` and kept equal to the definitions and the tests. The size of a use case MUST be reported apart from the size of the architecture.

**UC-006** A limitation that a use case exposes MUST be recorded in `evolution/gap-register.md` with its evidence and the scope it affects.

## 10. Versioning and releases

Normative.

**VER-001** The repository has one version, in `VERSION`, as `MAJOR.MINOR.PATCH`. The specification, the definitions, the tools and the documents share it. There is no separate specification version, and no file name carries a version.

**VER-002** The version MUST agree across `VERSION`, a line `Version <VERSION>.` near the top of `README.md`, the newest `## <version>` heading of `CHANGELOG.md` and the `Version:` line of this document. The validator rejects a repository where any of them disagree (VAL-018).

**VER-003** A release is a tag `v<VERSION>` on `main` and a GitHub release with the changelog entry as notes. A tag MUST NOT be moved or reused. A mistake is fixed in a new patch version.

**VER-004** The version is bumped in the same commit as the change that needs it. A change to a requirement is a minor version, and documentation and tooling fixes are patch versions.

## 11. Evolution and deferred features

Informative.

A change to a requirement needs a confirmed gap in `evolution/gap-register.md`, and usually two use cases. Proposals are in `evolution/proposal-0.8.0.md`, and decisions in `evolution/decisions.md`.

**Deferred: cardinality.** Not implemented in this version, because no definition needs a collection. When a Line needs per-element execution (for example, one clip per scene with independent retries), adopt cardinality: an Artifact reference ending in `[]` is an ordered collection; a Stage that declares an input as one and receives a collection runs once per element, and its outputs are collected in order. At most one input can trigger repetition, a repeated Stage cannot declare collection outputs, an empty collection fails the Stage, and each execution has its own attempts and acceptance. Also open: a Stage cannot appear twice in one Line.

## Annex A. Requirement index

Normative. Every requirement identifier of this document appears here once. The last column says how it is verified: the name of a test, `implementation` for a requirement that only an engine can meet, or `review` for one that is checked by reading.

| ID | Requirement | Verified by |
| --- | --- | --- |
| DEF-001 | Only the five entities exist. Domain concepts are Artifact contracts. | `test_the_business_output_model_adds_no_entity_field_or_rule` |
| DEF-002 | Ids match their pattern and are unique. | `test_validator_rejects_a_duplicate_id`, `test_validator_rejects_an_id_that_breaks_its_pattern` |
| DEF-003 | Every definition has a semantic version. | `test_validator_rejects_an_invalid_version` |
| DEF-004 | Definitions stay inside the YAML subset. | `test_fixture_validates` |
| DEF-010 | A Stage has the required fields and no others. | `test_validator_rejects_a_missing_stage_objective`, `test_validator_rejects_removed_stage_fields` |
| DEF-011 | Acceptance is a mapping of id to sentence. | `test_validator_rejects_an_invalid_acceptance_mapping` |
| DEF-012 | Outputs are validated against the Artifact contract. | review |
| DEF-013 | The executor is `logic`, `agent` or `human`. | `test_validator_rejects_an_unknown_executor` |
| DEF-014 | Deterministic mode requires the `logic` executor. | `test_validator_rejects_an_executor_that_conflicts_with_deterministic_mode` |
| DEF-015 | Contract and guidance are separate. | review |
| DEF-016 | Versioning of a Stage by the kind of change. | review |
| DEF-020 | A Line declares inputs, outputs and Stages. | `test_fixture_line_declares_its_inputs_outputs_and_stages` |
| DEF-021 | A Line declares no edges, and the graph is inferred. | `test_graph_prints_the_inferred_production_graph` |
| DEF-022 | A Line does not receive and produce one Artifact type. | `test_validator_rejects_a_line_that_receives_and_produces_one_artifact_type` |
| DEF-030 | A Factory declares its purpose, outputs and Lines. | `test_every_factory_directory_validates_with_no_exception` |
| DEF-031 | Factory outputs and Line outputs agree. | `test_validator_rejects_a_factory_output_no_line_produces`, `test_validator_rejects_an_undeclared_line_output` |
| DEF-040 | A Skill has its fields and an existing entrypoint. | `test_validator_rejects_a_missing_skill_entrypoint` |
| DEF-041 | A Skill declares no Artifacts or acceptance. | `test_validator_rejects_a_skill_that_declares_artifacts_or_acceptance` |
| DEF-042 | A Skill id never equals a Stage id. | `test_validator_rejects_a_skill_that_shares_a_stage_id` |
| DEF-050 | An Artifact type has its fields and a contract. | `test_validator_rejects_an_artifact_without_a_contract` |
| VAL-001 | Schema match, no unknown fields. | `test_validator_rejects_removed_stage_fields` |
| VAL-002 | References resolve. | `test_validator_rejects_an_unknown_stage_in_a_line` |
| VAL-003 | Every Stage input has a provider. | `test_validator_rejects_a_stage_input_without_an_upstream_producer` |
| VAL-004 | Every Stage input has one provider. | `test_validator_rejects_an_input_with_two_providers` |
| VAL-005 | The graph is acyclic. | `test_validator_rejects_a_stage_cycle` |
| VAL-006 | Every Line input is consumed. | `test_validator_rejects_an_unconsumed_line_input` |
| VAL-007 | Every Line output is produced. | `test_validator_rejects_a_line_output_no_stage_produces` |
| VAL-008 | Every Factory output is produced. | `test_validator_rejects_a_factory_output_no_line_produces` |
| VAL-009 | Every Line output is declared. | `test_validator_rejects_an_undeclared_line_output` |
| VAL-010 | Every Stage is used. | `test_validator_rejects_a_stage_no_line_uses` |
| VAL-011 | Stage and Skill ids do not collide. | `test_validator_rejects_a_skill_that_shares_a_stage_id` |
| VAL-012 | Deterministic requires logic. | `test_validator_rejects_an_executor_that_conflicts_with_deterministic_mode` |
| VAL-013 | Skill entrypoints exist. | `test_validator_rejects_a_missing_skill_entrypoint` |
| VAL-014 | Every Line is listed by its Factory. | `test_validator_rejects_a_line_its_factory_does_not_list` |
| VAL-015 | Stages and Lines are inside a Factory directory. | `test_validator_rejects_a_stage_outside_a_factory_directory` |
| VAL-016 | Every Skill and Artifact is used. | `test_validator_rejects_a_skill_and_an_artifact_no_stage_uses` |
| VAL-017 | Ids unique, patterns, semantic versions. | `test_validator_rejects_a_duplicate_id`, `test_validator_rejects_an_id_that_breaks_its_pattern`, `test_validator_rejects_an_invalid_version` |
| VAL-018 | The version agrees across files. | `test_validator_rejects_a_version_that_disagrees_across_files` |
| OPS-001 | Run identity and states. | implementation |
| OPS-002 | A waiting Run stays running. | implementation |
| OPS-003 | Stage execution states and recorded attempts. | implementation |
| OPS-004 | When a Run is done or failed. | implementation |
| OPS-005 | Only Operations decides. | implementation |
| OPS-006 | A definition does not change during a Run. | implementation |
| OPS-007 | Artifact instances follow their schema. | `test_operations_examples_conform_to_their_schemas` |
| OPS-008 | Stages exchange references, not content. | implementation |
| OPS-009 | Consumers check compatibility and keep provenance. | implementation |
| OPS-010 | Evidence records follow their schema. | `test_operations_examples_conform_to_their_schemas` |
| OPS-011 | A gate decides its Stage, Operations decides the Run. | implementation |
| OPS-012 | Operations records are append-only. | implementation |
| BIZ-001 | Business output adds no entity, field or rule. | `test_the_business_output_model_adds_no_entity_field_or_rule` |
| BIZ-002 | Specified, implemented and observed are told apart. | review |
| BIZ-003 | A result does not declare an outcome achieved. | review |
| UC-001 | A Factory is a complete use case. | `test_every_factory_has_its_document_graph_scenarios_and_test` |
| UC-002 | A use case document follows the template. | `test_every_use_case_document_follows_the_template` |
| UC-003 | Scenarios are real and honestly classified. | `test_scenario_acceptance_refers_to_real_criteria_of_its_lines`, `test_scenarios_that_need_execution_are_not_classed_as_representable` |
| UC-004 | Every Factory is in the README table. | `test_every_factory_is_listed_in_the_readme_use_case_table` |
| UC-005 | Metrics are generated and use case size is apart. | `test_generated_blocks_equal_the_computed_ones`, `test_use_case_metrics_are_not_presented_as_architecture_metrics` |
| UC-006 | Gaps are recorded with evidence and scope. | `test_gap_scopes_cover_every_gap_and_use_only_the_allowed_scopes` |
| VER-001 | One version for everything. | `test_validator_rejects_a_version_that_disagrees_across_files` |
| VER-002 | The version agrees across files. | `test_validator_rejects_a_version_that_disagrees_across_files` |
| VER-003 | Tags are not moved or reused. | review |
| VER-004 | The version is bumped with the change. | review |
| CONF-001 | A definition set conforms by passing the model and the rules. | `test_the_repository_validates` |
| CONF-002 | A Reference Factory conforms by the use case rules. | `test_every_factory_has_its_document_graph_scenarios_and_test` |
| CONF-003 | An engine conforms by the Operations requirements. | implementation |
| CONF-004 | Results are reported by level, and unexecuted levels are not passed. | `test_executed_results_match_the_defined_tests_and_passed` |
