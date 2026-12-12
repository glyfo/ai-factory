# AI Factory Core: architecture models and Factory Definition reference

Status: explanatory. The normative description of the definition format is [the specification](specification.md). This document explains the architecture around it and the boundaries between its parts.

## Naming

| Term | Meaning |
| --- | --- |
| AI Factory Core | The architecture that all AI Factories are defined with: the Factory Definition, Factory Operations and Factory Business Output models, the definition format, and the conformance framework. This repository's specification. |
| AI Factory | A production system defined with Core. It is a Factory with its Lines, Stages, Skills and Artifacts, for example GTM, Media, Marketing, Web or Software. |
| Reference Factory | An AI Factory in this repository that applies Core to a business domain, to show that Core applies. It is evidence for Core, not part of Core. |
| Engine, or implementation | Software and people that execute AI Factories under Core's Operations contract. Core does not include one. |

Core is the common part and an AI Factory is the specific part. A rule belongs in Core when every AI Factory needs it, whatever its domain. A concept that belongs to one domain, such as a page, a campaign or a brand, is an Artifact contract of that Factory, and never a Core entity. A strategy such as a go-to-market or a business strategy is something a Factory produces, as Artifacts, and Core has no strategy concept.

## Architectural models

AI Factory Core has three architectural models. Each has one responsibility and one authoritative document. The models describe different things, so none of them contains another.

| Model | Responsibility | Authoritative document | Status |
| --- | --- | --- | --- |
| Factory Definition | The reusable structure and contracts of production: Factory, Line, Stage, Skill and Artifact. | [specification.md](specification.md), explained here | Normative, checked by the validator |
| Factory Operations | The responsibilities and contracts that govern execution: Run state, Artifact instances, evidence, acceptance, continuity and recovery. | [operations.md](operations.md), with [stage-contract.md](stage-contract.md) and [observability.md](observability.md) | Contract. The records have schemas. A runtime implements it |
| Factory Business Output | The relation between business purpose, production objectives, produced Artifacts, deliverables, business acceptance and observed outcomes. | [business-output.md](business-output.md) | Explanatory. Adds no entity, field or rule |

- Operational records (Run, Stage execution, Attempt, Artifact instance, evidence) are not Factory Definition entities.
- The Operations contract is not its runtime implementation. The contract says what must be recorded and decided. An implementation chooses storage, orchestration and tools, and lives outside this repository.
- Materialized production results remain Artifacts in every model. Business value is documented, not added to the definition.

The repository is organized in four areas that are not models: the specification (the models' documents and schemas), the conformance framework (the validator, tests and fixture), the reference use cases (Factories and their documents) and architecture evolution (the gap register, decisions and proposals). The [README](../README.md#architecture) maps them to paths.

## Lifecycle responsibilities

Factory Engineering, Factory Operations and Factory Evolution are lifecycle responsibilities: what people and systems do over time. They are not models.

| Lifecycle responsibility | Works with |
| --- | --- |
| Factory Engineering | Writes and releases Factory Definition. |
| Factory Operations | Executes Factory Definition under the Operations contract and records what happened. |
| Factory Evolution | Reads Operations records, conformance results and observed outcomes, and proposes a new version of the definition or the contract. |

The words overlap on purpose: the Operations lifecycle responsibility is carried out by an implementation of the Operations model. Only the model has a contract. The lifecycle has no contract.

## Scope

AI Factory defines reusable production specifications. It does not define a model provider, agent framework, runtime, orchestration engine, storage system, or deployment platform.

AI Factory Definition contains Factory, Line, Stage, Skill, and Artifact. Together, they form the Factory Specification model. A new entity needs a distinct responsibility that the existing five entities cannot represent.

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

A Stage has a contract and guidance. The contract tells a consumer what it receives. It does not expose the producer's reasoning, provider, or tool chain, and a consumer does not depend on the executor or model. An implementation can change the guidance while it meets the contract. The fields of each part and the versioning rules are in [the specification](specification.md#2-stage). Producers retain the type version, validation result, and provenance with each Artifact instance. See the [Stage contract](stage-contract.md).

## Composition

Sequential, parallel and convergent work are shapes of the graph that a Line's Artifacts define. The rules of that graph, including the rule that a Line cannot receive and produce the same Artifact type, are in [the specification](specification.md#3-line). Model a new version of an Artifact that a Line receives as a distinct type.

Artifact contracts provide the boundary between Lines and Factories. A consumer checks type, contract version, validation status, freshness, permissions, and its own acceptance requirements before reuse.

## Execution

A Stage can move from exploratory work to adaptive, guided, or deterministic execution without changing its production responsibility. Factory Evolution proposes that change as a new Stage version. Operations never changes the mode of an approved Stage during a Run. Use a new contract version only when its observable inputs or outputs become incompatible.

Use frontier intelligence for discovery and open problems. Use specialized models, small models, scripts, APIs, or human review when they meet the measured requirements at lower cost. A Stage does not need to become deterministic.

## Engineering, operations, and evolution

Factory Engineering discovers production methods, compares alternatives, validates results, codifies knowledge, and releases approved definitions. Factory Operations runs approved definitions. Factory Evolution uses production evidence, conformance results and observed outcomes to improve a future definition. These are the lifecycle responsibilities described above.

Evidence can include quality reports, cost reports, failure reports, benchmarks, and human feedback. Evidence a Stage produces is an Artifact, for example a quality report. Evidence Operations records, such as cost, attempt results and feedback, is an Operations record, like a Run. A Run and its attempts are Factory Operations records that preserve provenance without expanding AI Factory Definition.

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

## Invariants

The fourteen invariants in the [README](../README.md#factory-specification-invariants) apply to every implementation. The rules that the repository validator checks are in [the specification](specification.md#6-validator). Factory Operations must enforce Artifact compatibility, freshness, permissions, and instance provenance.

## Open questions

The use cases add evidence to these questions. See the [gap register](architecture/gap-register.md) and the [proposal for 0.8.0](architecture/proposal-0.8.0.md).

- **Cardinality.** When a Line needs per-element execution (for example, one clip per scene with independent retries), adopt cardinality: an Artifact reference ending in `[]` is an ordered collection; a Stage that declares an input as one and receives a collection runs once per element, and its outputs are collected in order. At most one input can trigger repetition, a repeated Stage cannot declare collection outputs, an empty collection fails the Stage, and each execution has its own attempts and acceptance.
- A Stage cannot appear twice in one Line.
