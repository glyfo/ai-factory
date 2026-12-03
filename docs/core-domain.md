# Core domain

## Scope

AI Factory defines a domain model for production systems that use artificial intelligence. It does not define a model provider, a runtime, an orchestration framework or storage.

The domain has five entities.

| Entity | Responsibility |
| --- | --- |
| Factory | Organizes Lines around a production purpose. |
| Line | Coordinates Stages that produce declared Artifacts. |
| Stage | Transforms input Artifacts into output Artifacts. |
| Skill | Reuses knowledge or execution across Stages. |
| Artifact | Connects production through a materialized contract. |

`Factory → Line → Stage` is the organizational structure. Skills and Artifacts can be shared by more than one Factory, Line or Stage.

## Boundaries

A Stage is a transformation. An agent is one possible Stage implementation. A model, API, script and human review are also possible implementations.

An Artifact is any materialized input or output. It can be a document, an image, source code, a dataset, a test report or a reference to an external resource. Its role can change between input, intermediate result, output, reference and evidence without changing its type.

The Core Domain does not add entities for agents, models, tools, evaluators, gates, workflows, runs or business outputs. These concepts belong to execution, acceptance or operations.

## Contracts

Every Stage declares an objective, inputs, outputs, an execution mode, Skills and acceptance criteria. The contract names what crosses a boundary. It does not prescribe the reasoning process or a technology vendor.

An implementation can move from exploratory work to guided or deterministic execution while the Stage contract remains compatible. Use a new contract version when a consumer cannot safely accept the new output.

## Execution modes

| Mode | Meaning |
| --- | --- |
| `exploratory` | Resolves an open problem while operating within approved limits. |
| `adaptive` | Selects methods for a defined transformation. |
| `guided` | Follows a structured process. |
| `deterministic` | Runs a known transformation with code or an API. |

Choose the least expensive mode that meets measured quality, safety and reliability requirements.

## Engineering, operations and evolution

Factory Engineering discovers a process, compares alternatives, validates a definition and releases an approved version. Factory Operations runs approved definitions and produces Artifacts. Operational evidence, such as quality reports, cost records, failures and human feedback, informs the next engineering version.

The aim is to retain validated knowledge in Lines, Stages, Skills and contracts. Do not pay to rediscover a known process on every run.

## Invariants

1. A Factory declares a purpose and at least one Line.
2. A Line declares at least one output Artifact and one Stage.
3. A Stage declares at least one output Artifact and verifiable acceptance criteria.
4. An input Artifact is declared whenever a transformation requires it.
5. A Skill has one reusable responsibility.
6. An Artifact can feed multiple Stages and Lines.
7. Production dependencies are explicit and use compatible contracts.
8. Results can be traced to their origin.
9. Production definitions have versions.
10. Implementations can change without breaking compatible contracts.
11. Validate a new definition before production release.
