# AI Factory Core Specification

Version: 0.7.13

Status: working specification. Sections marked normative define requirements. Sections marked informative explain them.

Repository: `glyfo/ai-factory`. `VERSION` is the version of Core, and this specification shares it. A Factory has its own version.

## Abstract

AI Factory Core is the architecture that every AI Factory is defined with. An AI Factory, such as Business, GTM, Media, Web or Software, declares what a business wants produced as a Factory made of Lines, Stages, Skills and Artifacts. This specification defines the Factory Definition model and its file format, the validation rules that check it, the requirements an implementation must meet to execute Factories, and the way business meaning is related to production. It defines no engine. An engine implements it.

## 1. Introduction

Informative.

### Purpose

To give every AI Factory one common, verifiable definition, so that Factories built for different business domains can be validated, compared and run by any conforming engine.

### Scope

In scope: the five entities and their file format, the validation rules, the Operations contract requirements, the Business Output model rules, and the conformance classes.

Out of scope: a runtime, an engine, orchestration, model adapters, storage, provider configuration, and any business domain. A concept that belongs to one domain is an Artifact contract of that domain's Factory. It is not part of Core. Use cases, which apply Core to a business domain, are not part of this specification: they live in `reference/` and follow their own standard.

### How to read this document

Each section says whether it is normative or informative. A normative statement has an identifier such as `DEF-010` and uses MUST, MUST NOT, SHOULD or MAY. [traceability.md](../conformance/traceability.md) says how each is verified. The models are explained in [models.md](models.md). The Operations contract is detailed in [operations.md](operations.md) and the Business Output model in [business-output.md](business-output.md).

## 2. Conventions and terminology

Normative.

### Requirement language

The words MUST, MUST NOT, SHOULD and MAY are used as in RFC 2119. A requirement identifier is an area and a number: DEF (Factory Definition), VAL (validation), OPS (Factory Operations), BIZ (Business Output), CONF (conformance). An identifier is stable: a retired identifier is never reused, so numbers can have gaps.

### Formatting conventions

**DEF-004** Definitions MUST stay inside the YAML subset the validator parses: mappings, string scalars and lists of strings. They MUST NOT use lists of mappings, inline collections, block scalars or inline comments. An empty list cannot be written, so the field is omitted instead. A string value MUST NOT start and end with a double quote.

### Terms

| Term | Meaning |
| --- | --- |
| AI Factory Core | The project and the architecture that every AI Factory is defined with: the three models, the definition format and the conformance framework. |
| Core Specification | This document. It is the normative part of AI Factory Core. |
| AI Factory | A production system defined with Core, for example Business, GTM, Media, Web or Software. |
| Factory definition | What an implementer writes to define an AI Factory: a Factory with its Lines, Stages, Skills and Artifacts. Each file is a definition. |
| Engine | Software and people that execute AI Factories under the Operations contract. Also called an implementation. Core does not include one. |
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
| Engine | An implementation that executes Factories. | §7 |

**CONF-001** A definition set conforms when it satisfies the Factory Definition model (§5) and passes the validation rules (§6) with no exception for any Factory.

**CONF-003** An engine conforms when it satisfies the Operations requirements (§7). No conformance suite for engines exists yet.

A factory definition is not invalid because no engine implements it yet. The validation levels and how results are reported belong to the conformance framework: see [validation-levels.md](../conformance/validation-levels.md). How each requirement is verified is in [traceability.md](../conformance/traceability.md).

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

**DEF-005** An Artifact type MAY be used by any Stage, Line or Factory. A consumer MAY reuse an Artifact instance only as OPS-009 allows.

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

Execution modes:

| Mode | Use |
| --- | --- |
| `exploratory` | Discover a production method or resolve an open problem. |
| `adaptive` | Select methods for a defined transformation. |
| `guided` | Follow a structured process. |
| `deterministic` | Run a known transformation with code or an API. |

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

The inferred graph of the example Line, as the Artifacts define it:

```text
document-to-package 1.0.0
  brief.extract  <- source-document
  plan.design    <- brief.extract, style-guide
  plan.review    <- plan.design
  package.build  <- brief.extract, plan.review
```

Each line lists the providers of the Stage's inputs: Stages first, in Line order, then Line inputs.

### Factory

**DEF-030** A Factory MUST declare an `id`, `name`, `version`, `purpose`, the `outputs` Artifact ids it produces and the `lines` it contains. Its purpose states the business value it is meant to produce, not the technology it uses.

**DEF-031** Every Factory output MUST be produced by one of its Lines, and every Line output MUST be declared by its Factory.

### Skill

**DEF-040** A Skill MUST have `id`, `version`, `description` and `implementation`, and the implementation MUST have a `type` (`instructional`, `executable` or `hybrid`) and an `entrypoint` file that exists next to `skill.yaml`.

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

Normative. A validator MUST implement every rule and report the error shown. A rule that restates a requirement of §5 carries that requirement's identifier.

| ID | Rule | Error |
| --- | --- | --- |
| VAL-001 | Definitions match their schema. Unknown fields are rejected. | `unsupported field` |
| VAL-002 | Every Artifact, Skill, Stage and Line reference resolves. | `unknown <kind>` |
| VAL-003 | Each Stage input has a provider in its Line: a Line input or a Stage of the Line. | `Line '<id>': Stage '<stage>' input Artifact '<artifact>' has no Line input or upstream producer` |
| VAL-004 | Each Stage input has exactly one provider. | `Line '<id>': Stage '<stage>' input Artifact '<artifact>' has more than one provider` |
| VAL-005 | The inferred graph is acyclic. | `Line '<id>': Stage dependencies contain a cycle` |
| VAL-006 | Every Line input is consumed by a Stage of the Line. | `Line '<id>': input '<artifact>' is not consumed` |
| VAL-007 | Every Line output is produced by a Stage of the Line. | `Line '<id>': no Stage produces output Artifact '<artifact>'` |
| VAL-008 | Every Factory output is produced by one of its Lines. | `Factory '<id>': no Line produces output '<artifact>'` |
| VAL-009 | Every Line output is declared by its Factory. | `Factory '<id>': Line '<line>' produces undeclared Artifact '<artifact>'` |
| VAL-010 | Every Stage file is used by a Line of its Factory. | `Stage '<id>': not used by any Line` |
| DEF-042 | Stage and Skill ids never collide. | `Skill '<id>': id collides with Stage '<id>'` |
| DEF-014 | `deterministic` with an executor requires `logic`. | `Stage '<id>': deterministic mode requires executor 'logic'` |
| VAL-013 | Every Skill entrypoint exists. | `missing implementation entrypoint` |
| VAL-014 | Every Line is listed by the Factory in its directory. | `Line '<id>': not listed by Factory '<id>'` |
| VAL-015 | Every Stage and Line is inside a directory that holds a `factory.yaml`. | `is not inside a Factory directory with a factory.yaml` |
| VAL-016 | Every Skill and every Artifact is used by a Stage. | `Skill '<id>': not used by any Stage`, `Artifact '<id>': not used by any Stage` |
| DEF-002 | Ids are unique and match their pattern. | `duplicate ID`, `does not match required pattern` |
| DEF-003 | Versions are semantic. | `does not match required pattern` |

A definition set with no Factory is valid. Every Factory is validated by the same rules, with no exception.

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

**OPS-009** A consumer MUST accept an instance only when its type, contract version, validation status, freshness and permissions meet the consumer's requirements. A producer MUST retain provenance and validation status.

**OPS-010** An evidence record MUST conform to `spec/schemas/evidence.schema.json`. Evidence that a Stage produces is an Artifact, and evidence that Operations records is an Operations record.

**OPS-011** A human gate decides the result of its own Stage, and Operations decides whether the Run continues.

**OPS-012** Operations records are append-only. A correction MUST be a new record.

## 8. Factory Business Output

Normative for the rules below, and otherwise informative. [business-output.md](business-output.md) explains the model.

**BIZ-001** Business purpose, deliverables, business acceptance and observed outcomes MUST NOT be represented by a new entity, schema field or validator rule. A materialized result is an Artifact.

**BIZ-003** A production result MUST NOT declare a business outcome achieved. Outcomes enter a later Run as observations.
