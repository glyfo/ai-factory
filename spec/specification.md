# AI Factory Core Specification

Version: 0.7.23

Status: working specification. Sections marked normative define requirements. Sections marked informative explain them.

`VERSION` is the version of Core, and this specification shares it. A Factory has its own version.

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
| AIFact package | A ZIP archive with the extension `.aifact` that carries one Artifact with its contract: a portable representation, not an entity. |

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

**DEF-006** A Factory, a Line, a Stage, a Skill and an Artifact type MUST have a `name`, a short title for people of at most 80 characters. A name is for reading and never identifies: every reference uses the id. Each of them also has one sentence for people that says what it is for: `purpose` in a Factory, `objective` in a Stage, and `description` in a Line, a Skill and an Artifact type.

### Stage

One file per Stage.

```yaml
id: plan.review
version: 1.0.0
name: Review plan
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
| `name` | yes | A short title for people, at most 80 characters. |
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

**DEF-017** A Stage that does not declare `execution.executor` has the executor `logic` when its mode is `deterministic`, and `agent` otherwise.

**DEF-016** A contract change that can break a consumer or reject a previously accepted result MUST be a major version. A guidance change, or a new criterion that previously accepted results still pass, SHOULD be a minor version. A wording change is a patch.

### Line

One file per Line.

```yaml
id: document-to-package
version: 1.0.0
name: Document to package
description: Turn a source document into a reviewed package.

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

**DEF-020** A Line MUST declare a `name`, a `description`, `input_artifacts`, `output_artifacts` and `stages`. It declares what it receives, what it delivers and which Stages take part, and the description says in one sentence what it is for.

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

**DEF-040** A Skill MUST have `id`, `version`, `name`, `description` and `implementation`, and the implementation MUST have a `type` (`instructional`, `executable` or `hybrid`) and an `entrypoint` file that exists next to `skill.yaml`.

**DEF-041** A Skill MUST NOT declare Artifacts or acceptance.

### Artifact

**DEF-050** An Artifact type MUST have `id`, `version`, `name`, `description`, `format` and `contract`.

**DEF-051** An Artifact type MUST be valid on its own. It does not need a Stage, a Line or a Factory that uses it, and it is validated without any of them.

**DEF-052** An Artifact type MAY declare `kind`: `state`, what currently holds about a subject, or `fact`, something that happened. A type that declares none is not classified. Being an input or an output is a role in a Line, not a kind (see [models.md](models.md)).

**DEF-053** An Artifact type that declares `kind` MUST declare `subject`, the name of a field that its `contract.required_fields` lists and that identifies what the content is about. A type without `kind` MUST NOT declare `subject`.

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
| VAL-016 | Every Skill is used by a Stage. | `Skill '<id>': not used by any Stage` |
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

**OPS-010** An evidence record MUST conform to `spec/schemas/evidence.schema.json`. Evidence that a Stage produces is an Artifact, and evidence that Operations records is an Operations record. An evidence record MUST name exactly one target, an Artifact instance or an Attempt, and the author of feedback MUST NOT be a personal identity.

**OPS-011** A human gate decides the result of its own Stage, and Operations decides whether the Run continues.

**OPS-012** Operations records are append-only. A correction MUST be a new record.

**OPS-013** A Run, a Stage execution and an Attempt record MUST conform to `spec/schemas/run.schema.json`, `spec/schemas/stage-execution.schema.json` and `spec/schemas/attempt.schema.json`. A Run record MUST carry the `definition_digest` of the definitions it started with. A cost, a token count or a time that is not known MUST be absent and MUST NOT be zero.

**OPS-014** A human gate produces the output Artifact of its Stage through its decision: the person supplies it, or the approved input is carried forward as it is. In both cases the output MUST meet its contract like any other output, and a gate that rejects produces none. When the Stage declares several inputs, the decision MUST apply to the content of every one of them, and a change to any of them voids it. When the Stage declares several outputs, the person MUST supply each of them: an input is carried forward only when the Stage has one input and one output.

**OPS-015** When acceptance refuses an input, the Attempt MUST still be recorded, with the outcome `failed` and an executor entry of `logic` whose result is `refused` and whose reason names the input and the cause. No executor runs.

**OPS-016** Operations MAY request a Run of a Line on its own only when a start policy, kept outside the definition, names the Line and the input type that starts it. It does so when an accepted instance of that type appears and every other input has an accepted instance. An input whose type declares the same `subject` as the starting type MUST be an instance with the same value of that field. Operations MUST NOT request two such Runs of one Line version for the same starting instance, it MUST limit the length of a chain of such Runs, counting an Artifact that Operations assembles as part of the chain, and it MUST tell a person when such a Run fails or cannot be requested. The `inputs` of the Run record the instances it used.

**OPS-017** For a `state` type, the current instance of a subject is the one accepted last; it replaces the earlier ones as current and does not change them. For a `fact` type, no instance replaces another: a consumer of the facts of a subject considers all the accepted ones, and a correction is a new instance.

**OPS-018** A Stage execution that changes something outside the Factory MUST record the result of the action as an Artifact, and Operations MUST NOT repeat the action in a retry until it has checked whether the earlier Attempt took effect.

## 8. Factory Business Output

Normative for the rules below, and otherwise informative. [business-output.md](business-output.md) explains the model.

**BIZ-001** Business purpose, deliverables, business acceptance and observed outcomes MUST NOT be represented by a new entity, schema field or validator rule. A materialized result is an Artifact.

**BIZ-003** A production result MUST NOT declare a business outcome achieved. Outcomes enter a later Run as observations.

## 9. Artifact package

Normative for the package format and for the tools that read it. [artifact-package.md](artifact-package.md) explains the format, the layout, the manifest and the limits. An AIFact package is a representation of an Artifact and of its contract. It adds no entity, no Operations record and no rule to the Factory Definition model.

**PKG-001** An AIFact package MUST be a ZIP archive, SHOULD use the extension `.aifact` and MUST have the media type `application/vnd.ai-factory.artifact+zip`. It represents one Artifact: one contract, one content and optional evidence.

**PKG-002** A package MUST have as its first entry, stored and at the start of the archive, a file `mimetype` that contains exactly the media type, followed by `manifest.json`, `contract/artifact.yaml` and at least one file under `content/`. It MAY have `contract/schema.json`, `contract/CONTRACT.md` and files under `evidence/`. It MUST NOT have any other entry.

**PKG-003** `manifest.json` MUST conform to `spec/schemas/aifact-manifest.schema.json`. A reader MUST reject a `package_version` it does not support, and MUST NOT guess.

**PKG-004** The manifest MUST list every file of the package except `mimetype` and `manifest.json`, each with `path`, `media_type`, `sha256` and `size`, and MUST name an entrypoint that is one of them. A listed file that is missing, an unlisted file, and a size or digest that differs MUST each be reported as an integrity failure. The manifest MUST NOT list itself, so that no digest depends on its own value.

**PKG-005** The content digest of an Artifact MUST be computed from the inventory, as the SHA-256 of the lines `<sha256>  <path>` of the files under `content/` in path order, and MUST NOT be stored in the manifest. An Artifact instance MAY carry it in `digest`.

**PKG-006** The contract in the package MUST be the contract of the Artifact version that the manifest names, and a package MUST be resolved from its own contract and never from a mutable remote reference. A consumer decides compatibility by Artifact id and contract version, and a breaking contract change is a major version (DEF-016).

**PKG-007** A package and its working directory MUST be equivalent: packing then unpacking MUST preserve every path and every byte, and repacking unchanged content MUST NOT change the Artifact id, the contract version or the content digest.

**PKG-008** A tool SHOULD pack deterministically, with a fixed order of entries and fixed metadata, so that the same content gives the same bytes. A tool MUST NOT require compression, and a reader MUST accept stored and deflated entries and reject every other method.

**PKG-009** A reader MUST reject a package with an absolute path, a path with `..`, `.` or an empty segment, a backslash, a duplicate entry (case differences included), a symbolic link or special file, an encrypted entry, or an entry outside the layout.

**PKG-010** A reader MUST enforce limits on the number of entries, the size of an entry, the total size and the compression ratio, and MUST count the bytes it reads and not trust the sizes the archive declares. The default limits are in [artifact-package.md](artifact-package.md#limits).

**PKG-011** Inspecting, validating and unpacking a package MUST NOT execute its content or follow a reference in it. Content is untrusted data.

**PKG-012** Validation MUST be reported in separate layers, package, integrity, definition, content and provenance, and a layer that cannot be evaluated because an earlier one failed MUST say so. Validating a package MUST NOT need a Factory, a Line, a Stage or a Run. Acceptance, operational and business validation are not decided by a package and MUST be reported as not evaluated.

**PKG-013** The origin of an Artifact instance, `produced_by`, MUST be one of: a Factory execution (`factory_version`, `line`, `stage`, `run`), `direct` with a `producer`, `imported` with a `source`, or `unknown`. A producer MUST NOT invent a Factory, a Line, a Stage, a Run or validation evidence for an Artifact that a Factory did not produce, and an unknown origin MUST stay unknown.

**PKG-014** A valid package is not an accepted Artifact. A consumer MUST decide acceptance under OPS-009 by verifying integrity and validating the content against the contract itself, and MUST NOT rely only on validation or acceptance that the package declares about itself. A package without Factory execution provenance MAY satisfy a content contract, and does not show that a Factory execution conformed.
