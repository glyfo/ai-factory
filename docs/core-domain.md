# Core Domain reference

## Scope

AI Factory defines a production domain. It does not define a model provider, agent framework, runtime, orchestration engine, storage system, or deployment platform.

The Core Domain contains Factory, Line, Stage, Skill, and Artifact. A new entity needs a distinct responsibility that the existing five entities cannot represent.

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

A Stage contract declares its objective, inputs, outputs, execution mode, Skills, dependencies, and acceptance criteria. The contract tells a consumer what it receives. It does not expose the producer's reasoning, model, provider, or tool chain.

Definitions use semantic versions. A backward-compatible change can use a minor or patch version. A contract change that a consumer cannot accept needs a new major version. Producers retain the type version, validation result, and provenance with each Artifact instance.

## Composition

A Line can express sequential, parallel, convergent, and conditional work. Stage `depends_on` links a Stage to its required predecessor Stages. A `when` value records an optional execution condition. The runtime evaluates `when`; the repository checks that dependencies resolve and form an acyclic graph.

Artifact contracts provide the boundary between Lines and Factories. A consumer checks type, contract version, validation status, freshness, permissions, and its own acceptance requirements before reuse.

## Execution

A Stage can move from exploratory work to adaptive, guided, or deterministic execution without changing its production responsibility. Use a new contract version only when its observable inputs or outputs become incompatible.

Use frontier intelligence for discovery and open problems. Use specialized models, small models, scripts, APIs, or human review when they meet the measured requirements at lower cost. A Stage does not need to become deterministic.

## Engineering, operations, and evolution

Factory Engineering discovers production methods, compares alternatives, validates results, codifies knowledge, and releases approved definitions. Factory Operations runs approved definitions. Factory Evolution uses production evidence to improve a future definition.

Evidence can include quality reports, cost reports, failure reports, benchmarks, and human feedback. Evidence is an Artifact. A run and its trace are operational records that preserve provenance without expanding the Core Domain.

## Boundaries

| Concept | Representation |
| --- | --- |
| Agent | Execution mechanism |
| Model | Execution configuration |
| Capability | Skill implementation |
| Tool | Skill or execution dependency |
| Contract | Artifact or Stage specification |
| Evaluator | Acceptance mechanism |
| Gate | Acceptance or release policy |
| Task | Internal execution unit |
| Run | Operational execution record |
| Evidence | Artifact |
| Business output | Declared output Artifact |
| Deliverable | Artifact used for delivery |
| Workflow | Line execution structure |

## Invariants

The fourteen invariants in the [README](../README.md#domain-invariants) apply to every implementation. The repository validator checks definition shape, identifier uniqueness, reference resolution, explicit Stage dependencies, dependency cycles, Line outputs, and Factory output declarations. Runtime systems must enforce artifact compatibility, freshness, permissions, and instance provenance.
