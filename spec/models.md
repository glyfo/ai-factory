# AI Factory Core: architecture models and Factory Definition reference

Status: explanatory. The normative description of the definition format is [the specification](specification.md). This document explains the architecture around it and the boundaries between its parts.

## Naming

The terms AI Factory Core, Core Specification, AI Factory, Factory definition and Engine are defined in [the specification](specification.md#terms). This section explains how to use them.

Core is the common part and an AI Factory is the specific part. A rule belongs in Core when every AI Factory needs it, whatever its domain. A concept that belongs to one domain, such as a page, a campaign or a brand, is an Artifact contract of that Factory, and never a Core entity. A strategy such as a go-to-market or a business strategy is something a Factory produces, as Artifacts, and Core has no strategy concept.

## Architectural models

AI Factory Core has three architectural models. Each has one responsibility and one authoritative document. The models describe different things, so none of them contains another.

| Model | Responsibility | Authoritative document | Status |
| --- | --- | --- | --- |
| Factory Definition | The reusable structure and contracts of production: Factory, Line, Stage, Skill and Artifact. | [specification.md](specification.md), explained here | Normative, checked by the validator |
| Factory Operations | The responsibilities and contracts that govern execution: Run state, Artifact instances, evidence, acceptance, continuity and recovery. | [operations.md](operations.md), with [stage-contract.md](stage-contract.md) and [observability.md](observability.md) | Contract. The records have schemas. A runtime implements it |
| Factory Business Output | The relation between business purpose, production objectives, produced Artifacts, deliverables, business acceptance and observed outcomes. | [business-output.md](business-output.md) | Explanatory. Adds no entity, field or rule |

- Operational records (Run, Stage execution, Attempt, Artifact instance, evidence) are not Factory Definition entities.
- An Artifact package (`.aifact`) is a portable representation of an Artifact and its contract. It is not an entity and not a fourth model, and a Factory is not needed to produce one. See [artifact-package.md](artifact-package.md).
- The Operations contract is not its runtime implementation. The contract says what must be recorded and decided. An implementation chooses storage, orchestration and tools, and lives outside this repository.
- Materialized production results remain Artifacts in every model. Business value is documented, not added to the definition.

The repository is organized in three areas that are not models: the specification (the models' documents and schemas), the conformance framework (the validator, tests and fixture), and neutral examples of the formats. The [README](../README.md#repository-layout) shows them in the layout.

## Lifecycle responsibilities

Factory Engineering, Factory Operations and Factory Evolution are lifecycle responsibilities: what people and systems do over time. They are not models.

| Lifecycle responsibility | Works with |
| --- | --- |
| Factory Engineering | Writes and releases Factory Definition. |
| Factory Operations | Executes Factory Definition under the Operations contract and records what happened. |
| Factory Evolution | Reads Operations records, conformance results and observed outcomes, and proposes a new version of the definition or the contract. |

The words overlap on purpose: the Operations lifecycle responsibility is carried out by an implementation of the Operations model. Only the model has a contract. The lifecycle has no contract.

```text
Factory Engineering → factory definitions → Factory Operations
        ↑                                          │
        └──────── operational evidence ← produced Artifacts
```

## Scope

AI Factory defines reusable production specifications. It does not define a model provider, agent framework, runtime, orchestration engine, storage system, or deployment platform.

The Factory Definition model contains Factory, Line, Stage, Skill, and Artifact. Together, they describe a factory definition. A new entity needs a distinct responsibility that the existing five entities cannot represent.

## Entity responsibilities

| Entity | Responsibility | Does not represent |
| --- | --- | --- |
| Factory | Organizes Lines around a production purpose. | An agent, pipeline instance, or infrastructure. |
| Line | Coordinates transformations that produce declared Artifacts. | A fixed linear workflow. |
| Stage | Transforms input Artifacts under a verifiable contract. | An agent or model. |
| Skill | Reuses knowledge or execution. | A production result owner. |
| Artifact | Materializes and exchanges production results. | A permanent input or output class. |

Factory, Line, and Stage form the organizational hierarchy. Skills and Artifacts can be shared across that hierarchy.

## Contracts and versions

A Stage has a contract and guidance. The contract tells a consumer what it receives. It does not expose the producer's reasoning, provider, or tool chain, and a consumer does not depend on the executor or model. An implementation can change the guidance while it meets the contract. The fields of each part and the versioning rules are in [the specification](specification.md#stage). Producers retain the type version, validation result, and provenance with each Artifact instance. See the [Stage contract](stage-contract.md).

## Composition

Artifacts connect Lines in several patterns. The rules of the graph that a Line's Artifacts define are in [the specification](specification.md#line).

```text
Sequential:  Line A → Artifact A → Line B → Artifact B

Parallel:    Brief → Report Line
                   → Presentation Line
                   → Summary Line

Convergent:  Style Guide ─────┐
             Product Profile ─┼── Campaign Line → Campaign
             Market Research ─┘
```

Factories can also compose across domains. A research report can feed a publishing Factory and a marketing Factory without either depending on the other's runtime.

Artifact contracts provide the boundary between Lines and Factories. A consumer checks type, contract version, validation status, freshness, permissions, and its own acceptance requirements before reuse.

### State that changes over time

Some things a business handles keep changing, such as the stock of an item or the standing of a case. No Artifact is updated in place (OPS-007, DEF-022). State is represented with four roles of Artifact. They are roles, not entities.

| Role | What it is | `kind` |
| --- | --- | --- |
| Reference | What is stable and approved. A change is a new instance. | `state` |
| Baseline | The state observed at one moment. | `state` |
| Event | One accepted change. It is never edited, and a correction is another event. | `fact` |
| Status | The state computed from a baseline and its events. It is never written by hand. | `state` |

Operations can assemble a log, an Artifact that lists the accepted events in order. A Line that needs the state reads the status. A Line that changes it produces an event.

## Execution

A Stage can move from exploratory work to adaptive, guided, or deterministic execution without changing its production responsibility. Factory Evolution proposes that change as a new Stage version. Operations never changes the mode of an approved Stage during a Run. Use a new contract version only when its observable inputs or outputs become incompatible.

Use frontier intelligence for discovery and open problems. Use specialized models, small models, scripts, APIs, or human review when they meet the measured requirements at lower cost. A Stage does not need to become deterministic.

## Engineering, operations, and evolution

Factory Engineering discovers production methods, compares alternatives, validates results, codifies knowledge, and releases approved definitions. Factory Operations runs approved definitions. Factory Evolution uses production evidence, conformance results and observed outcomes to improve a future definition. These are the lifecycle responsibilities described above.

Evidence can include quality reports, cost reports, failure reports, benchmarks, and human feedback. Evidence a Stage produces is an Artifact, for example a quality report. Evidence Operations records, such as cost, attempt results and feedback, is an Operations record, like a Run. A Run and its attempts are Factory Operations records that preserve provenance without expanding the Factory Definition model.

## Boundaries

| Concept | Representation |
| --- | --- |
| Agent | Execution mechanism |
| Model | Execution configuration |
| Capability | Skill implementation |
| Tool | Skill or execution dependency |
| Contract | Artifact or Stage specification |
| Evaluator | Skill capability or Operations mechanism that produces acceptance evidence |
| Gate | Acceptance or release policy |
| Task | Internal execution unit |
| Run | Operational execution record |
| Evidence | Artifact when a Stage produces it; Operations record otherwise. |
| Business output | Declared output Artifact. See the [Business Output Model](business-output.md) |
| Deliverable | Artifact used for delivery |
| Workflow | Line execution structure |

## Principles

- Start with the desired Artifact, then discover the required transformations and choose an execution strategy.
- Represent every materialized production result as an Artifact.
- Reuse compatible, valid Artifacts and Skills before producing new ones.
- Define contracts at production boundaries without prescribing internal reasoning.
- Give capable intelligence enough flexibility to solve open problems. Add structure after validating the process.
- Use advanced intelligence to engineer production systems when possible, then use specialized or deterministic execution for known work.
- Keep definitions independent of models, providers, and runtime technology.
- Verify acceptance criteria before release.
- Turn recurring evidence into improvements to Lines, Stages, Skills, contracts, or acceptance criteria.
- Keep the Factory Definition model limited to its five entities.

## Requirements

Every rule of the Factory Definition model, the validation rules and the Operations requirements has an identifier in [the specification](specification.md). The validator checks the definition and validation rules. An engine must meet the Operations requirements.

## Open questions

Factories defined in this format add evidence to these questions.

- **Cardinality.** When a Line needs per-element execution (for example, one clip per scene with independent retries), adopt cardinality: an Artifact reference ending in `[]` is an ordered collection; a Stage that declares an input as one and receives a collection runs once per element, and its outputs are collected in order. At most one input can trigger repetition, a repeated Stage cannot declare collection outputs, an empty collection fails the Stage, and each execution has its own attempts and acceptance.
- A Stage cannot appear twice in one Line.
- **Identity across definition sets.** An id is unique for each entity, with no namespace. Factories written apart can give the same id to different things, and they collide only when joined.
- **Contracts across repositories.** A contract resolves only inside one definition root, so a Factory kept apart holds a copy of each contract it consumes.
- **Shape of fields.** A contract names its required fields and not their shape, so a `logic` Stage has to assume it.
- **Which Line starts.** OPS-016 lets Operations start a Line under a start policy kept outside the definition. A Line chosen by a condition, such as what a customer asks for, cannot be expressed yet.
- **Collections between Lines.** When Operations assembles a log from the Artifacts of one Line for another, the definitions do not show that the two are connected. Cardinality would show it.
