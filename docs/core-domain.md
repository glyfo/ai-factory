# AI Factory Definition reference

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

A Stage has a contract and guidance. The **contract** is its objective, input Artifacts, output Artifacts, and acceptance criteria. Consumers depend on it. The **guidance** is its Skills and execution (mode and executor). An implementation can change the guidance while it meets the contract. See the [Stage contract](stage-contract.md). The contract tells a consumer what it receives. It does not expose the producer's reasoning, provider, or tool chain, and a consumer does not depend on the executor or model.

Definitions use semantic versions. A contract change that can break a consumer or reject a previously accepted result is major (remove or change an input or output, tighten acceptance). A guidance change, or a new criterion that previously accepted results still pass, is minor. A wording change is patch. A change to the definition file format is covered by the specification version, not by definition versions. Producers retain the type version, validation result, and provenance with each Artifact instance.

## Composition

A Line lists its Stages. The production graph follows from the Artifacts each Stage consumes and produces. The validator rejects inputs with no provider or more than one, and cycles. Sequential, parallel and convergent work are shapes of that graph.

A Line cannot receive and produce the same Artifact type, because consumers would have two providers. Model a new version of an Artifact the Line receives as a distinct type.

Artifact contracts provide the boundary between Lines and Factories. A consumer checks type, contract version, validation status, freshness, permissions, and its own acceptance requirements before reuse.

## Execution

A Stage can move from exploratory work to adaptive, guided, or deterministic execution without changing its production responsibility. Factory Evolution proposes that change as a new Stage version. Operations never changes the mode of an approved Stage during a Run. Use a new contract version only when its observable inputs or outputs become incompatible.

Use frontier intelligence for discovery and open problems. Use specialized models, small models, scripts, APIs, or human review when they meet the measured requirements at lower cost. A Stage does not need to become deterministic.

## Engineering, operations, and evolution

Factory Engineering discovers production methods, compares alternatives, validates results, codifies knowledge, and releases approved definitions. Factory Operations runs approved definitions. Factory Evolution uses production evidence to improve a future definition.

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
| Business output | Declared output Artifact |
| Deliverable | Artifact used for delivery |
| Workflow | Line execution structure |

## Invariants

The fourteen invariants in the [README](../README.md#factory-specification-invariants) apply to every implementation. The repository validator checks definition shape, identifier uniqueness, reference resolution, Artifact providers inferred from each Line, dependency cycles, unconsumed Line inputs, unused Stage files, Stage and Skill id collisions, Line outputs, and Factory output declarations. Factory Operations must enforce Artifact compatibility, freshness, permissions, and instance provenance.

## Open questions

The use cases add evidence to these questions. See the [gap register](architecture/gap-register.md) and the [proposal for 0.8.0](architecture/proposal-0.8.0.md).

- **Cardinality.** When a Line needs per-element execution (for example, one clip per scene with independent retries), adopt cardinality: an Artifact reference ending in `[]` is an ordered collection; a Stage that declares an input as one and receives a collection runs once per element, and its outputs are collected in order. At most one input can trigger repetition, a repeated Stage cannot declare collection outputs, an empty collection fails the Stage, and each execution has its own attempts and acceptance.
- A Stage cannot appear twice in one Line.
