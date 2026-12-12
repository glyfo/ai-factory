# AI Factory Core

**The core architecture that every AI Factory is defined with.**

Version 0.7.7. AI Factory Core specification: [docs/specification.md](docs/specification.md). The repository has one version, in [`VERSION`](VERSION). Read a released version from its tag, `v` followed by the version; `main` can be ahead of the latest release.

## What AI Factory Core is

AI Factory Core is the part that stays the same from one AI Factory to the next. A Factory such as GTM, Media, Marketing, Web or Software is built on Core: it chooses its business purpose and its strategy, and it uses Core's five entities and three models to define its production, its governance and its business meaning. Core defines how any such Factory is specified, how its execution must be governed, and how its business value is described.

| Layer | What it is | Where |
| --- | --- | --- |
| AI Factory Core | The architecture: the definition format, the Operations contract, the Business Output Model and the conformance framework. This repository's specification. | `docs/`, `schemas/`, `scripts/`, `tests/` |
| Reference Factories | Factories that apply Core to a business domain, as evidence for Core. Web is complete. GTM, Media, Software and Marketing are candidates. | `factories/`, `skills/`, `artifacts/`, `docs/use-cases/` |
| Implementations | Engines that execute Factories under Core's Operations contract. None is in this repository. | Outside |

Core is a specification and not an engine. An engine implements Core's Operations contract, so that any Factory defined with Core can run on it. The terms are fixed in [core-domain.md](docs/core-domain.md#naming).

An AI Factory, in Core's terms, is a production system whose **Factory** declares what a business wants produced and why. It is made of **Lines**, which turn input **Artifacts** into output Artifacts through **Stages**, which use reusable **Skills**. Each Stage states what it must produce and when the result is accepted. The architecture describes the production, how its execution must be governed, and what it means for the business. It does not depend on a business domain, model provider, AI model, or execution runtime.

| Entity | In one line |
| --- | --- |
| Factory | Organizes Lines around a business purpose. |
| Line | Turns input Artifacts into output Artifacts through Stages. |
| Stage | One transformation, with an objective and acceptance criteria. |
| Skill | A reusable technique, written as instructions. |
| Artifact | Any production result, with a contract. |

**What Core is not.** This repository is a reference specification, not a runtime or an engine. It contains no orchestration, model adapters, executables, storage or provider configuration. A definition says what must be produced and accepted, and a separate implementation decides how. The validator only checks that definitions are consistent.

**What it contains.** The Core specification and its schemas, a conformance framework that checks them, reference Factories that apply Core to a business domain, and the evidence used to evolve it. The [use cases](#use-cases) are complete Factories.

## Repository layout

```text
ai-factory/
├── VERSION          The single repository version
├── README.md        This file
├── CHANGELOG.md     One entry per release
├── CONTRIBUTING.md  How to change the repository: playbooks for each kind of change
├── SECURITY.md      How to report a vulnerability
├── LICENSE          Apache License 2.0
├── requirements.txt No dependencies, on purpose
├── docs/
│   ├── specification.md   The normative specification
│   ├── core-domain.md     The three models and the entity boundaries
│   ├── operations.md      The Operations contract (with stage-contract.md, observability.md)
│   ├── business-output.md The Business Output Model
│   ├── use-cases/         Standard, template, one document per use case, its scenarios and graph
│   └── architecture/      Gap register, decisions, validation report, proposal for the next version
├── schemas/         JSON Schema contracts
├── factories/       Factory, Line and Stage definitions, one directory per use case
├── skills/          Skill definitions, in groups
├── artifacts/       Artifact type definitions and contracts
├── scripts/         check.py, validate_definitions.py, report_validation.py
└── tests/           Tests by validation level
    ├── fixtures/    Minimal conformance Factory
    └── use_cases/   Scenario tests, one file per use case
```

Every directory has a `README.md` that says what goes in it. To find the rule for something, use the [documentation map](#documentation-map).

## Check the repository

The repository needs Python 3.10 or later and has no dependencies.

```bash
python3 scripts/check.py                      # run every check, one exit code
python3 scripts/validate_definitions.py --graph   # print each Line's inferred graph
python3 scripts/report_validation.py --write  # refresh the generated metrics
```

`check.py` validates the definitions and runs the whole suite: the specification and fixture, every Factory as a complete use case, every scenario, and the consistency of the documents. CI runs it on every push. To change something, follow the matching playbook in [CONTRIBUTING.md](CONTRIBUTING.md).

## Architecture

AI Factory defines the architecture of business-oriented production systems through three models. A conformance framework verifies that the architecture is consistent, reference use cases show that it applies, implementations realize it, and observed business outcomes evaluate whether it works. Architecture evolution uses the evidence from all of them to improve the specification.

### Three models

| Model | Responsibility |
| --- | --- |
| Factory Definition | The reusable structure and contracts of production, with five entities. |
| Factory Operations | The responsibilities and contracts that govern execution, state, evidence, acceptance, continuity and recovery. |
| Factory Business Output | The relation between business purpose, production objectives, produced Artifacts, deliverables, business acceptance and observed outcomes. |

Operational records are not Definition entities. An Operations contract is not a runtime. Business Output adds no entity or schema field: results stay Artifacts. Factory Engineering, Factory Operations and Factory Evolution are lifecycle responsibilities and not models. The detail is in [core-domain.md](docs/core-domain.md#architectural-models).

### Four areas

| Area | Responsibility | Where |
| --- | --- | --- |
| Architecture specification | The models, the definition format and the contracts. | `docs/specification.md`, `docs/core-domain.md`, `docs/operations.md`, `docs/stage-contract.md`, `docs/observability.md`, `docs/business-output.md`, `schemas/` |
| Conformance framework | Verifies consistency of definitions, documents and use cases. | `scripts/`, `tests/`, `tests/fixtures/` |
| Reference use cases | Concrete applications of the architecture to a business domain. | `factories/`, `skills/`, `artifacts/`, `docs/use-cases/` |
| Architecture evolution | Evidence, decisions and proposals for the next version. | `docs/architecture/` |

### Documentation map

Every rule has one authoritative document. Other documents link to it instead of restating it.

| Topic | Authoritative document | Status |
| --- | --- | --- |
| Definition format, validator rules, validation levels, repository version | [specification.md](docs/specification.md) | Normative |
| Entity responsibilities, boundaries, models, lifecycle | [core-domain.md](docs/core-domain.md) | Explanatory |
| Runs, Artifact instances, evidence, contract versus implementation | [operations.md](docs/operations.md) | Contract |
| Executors, human gates, attempts, proposed extensions | [stage-contract.md](docs/stage-contract.md) | Contract and proposals |
| Records, views, OpenTelemetry mapping | [observability.md](docs/observability.md) | Contract |
| Business purpose, deliverables, acceptance, outcomes | [business-output.md](docs/business-output.md) | Explanatory |
| Use case structure and scenarios | [use-cases/README.md](docs/use-cases/README.md) | Standard |
| Findings, decisions, validation results, the next version | [docs/architecture/](docs/architecture/gap-register.md) | Evidence, not normative |
| Factory Specification invariants | This README | Normative |

## AI Factory Definition

The Factory Definition model has five entities. Together, they describe what a Factory can produce and how its production process is specified. They do not describe an execution in progress.

| Entity | Responsibility | Example |
| --- | --- | --- |
| Factory | Organizes production around a purpose. | `example` |
| Line | Coordinates Stages that produce Artifacts. | `document-to-package` |
| Stage | Transforms input Artifacts into output Artifacts. | `plan.design` |
| Skill | Packages reusable knowledge or execution. | `outline.structure` |
| Artifact | Materializes a production input or output. | `plan.json` |

```text
Factory
  └── Lines
        └── Stages
              ├── input Artifacts
              ├── Skills
              ├── execution strategy
              ├── acceptance criteria
              └── output Artifacts
```

A Factory organizes Lines. A Line coordinates Stages. A Stage consumes and produces Artifacts. Skills can be reused across Stages, Lines, and Factories. Artifacts connect production processes.

```text
AI Factory Definition

Factory Specification

Factory → Line → Stage → Artifact
                    ↑
                  Skill
```

The five entities belong to AI Factory Definition. They are the Factory Specification model. They do not record the state, cost, attempts, evidence, or final operational decision of an individual production request.

## Run

A Run belongs to Factory Operations. It does not belong to AI Factory Definition or to the Factory Specification model.

A Run is the operational record for one authorized execution of a versioned Line with explicit input Artifact instances. It records the execution state, Stage attempts, produced Artifact instances, evidence, cost, duration, and final decision.

```text
Factory Operations

Run → executes one versioned Line
    → records state, attempts, evidence, cost, and final decision
```

A Line can have many Runs. A Run does not define a new production method or change the Line. It records what happened when Operations executed that Line for a particular request. A Line is a reusable definition, so it does not become `done` or `failed`. Its Runs do.

A Run has one lifecycle and two terminal states:

```text
requested → running
              ├── done
              └── failed
```

`done` is the successful terminal state. It means that Operations completed the Line, accepted its final Artifacts, and approved release when the Line requires it. `failed` is the unsuccessful terminal state. It means that Operations could not complete the Line within its acceptance and recovery policies. A release decision is a final operational gate, not a Run status. If release is required, approval moves the Run to `done` and rejection moves it to `failed`.

A Stage in the Factory Specification also has no execution state. Each Stage execution inside a Run has its own lifecycle:

```text
pending → running
            ├── done
            └── failed
```

An unsuccessful attempt can retry while the recovery policy permits it. The Stage execution becomes `failed` only when Operations cannot recover it. A Run becomes `done` only when every required Stage execution is `done`. A Run becomes `failed` when a required Stage execution cannot recover, or when its final release decision rejects the result.

```text
Line: document-to-package v1.0.0
  ├── Run: run-001
  ├── Run: run-002
  └── Run: run-003
```

The difference is deliberate. Factory, Line, Stage, Skill, and Artifact are reusable, versioned parts of a Factory Specification. A Run is a mutable execution instance created by Factory Operations.

## Factory

A Factory declares its purpose, output Artifact types, and available Lines. It declares what it produces, not how a runtime implements each operation.

```yaml
id: example
name: Example Factory
version: 1.0.0
purpose: Turn a source document into a reviewed package. Conformance fixture, not a use case.
outputs:
  - package
lines:
  - document-to-package
```

Factories can organize media, software, marketing, sales, research, education, finance, or another domain. Factories exchange Artifacts through compatible contracts and do not expose their internal implementation.

## Line

A Line coordinates one or more Stages to produce declared Artifacts. Its Stages can run sequentially, in parallel, or after several branches converge.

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

A Line declares what it receives, what it delivers, and which Stages take part. It declares no edges: order and parallelism follow from the Artifacts. The rules are in [the specification](docs/specification.md#3-line). `python3 scripts/validate_definitions.py --graph` prints the inferred graph of every Line.

## Stage

A Stage is the unit of production transformation. It declares an objective, input Artifacts, output Artifacts, execution mode, Skills, and acceptance criteria.

```yaml
id: plan.design
version: 1.0.0
objective: Design the structure of a deliverable from a brief and a style guide.

input_artifacts:
  - brief
  - style-guide

output_artifacts:
  - plan

execution:
  mode: adaptive

skills:
  - outline.structure

acceptance:
  brief-coverage: Every section of the plan traces to a point in the brief.
  style-consistency: The plan follows the style guide.
```

The fields of a Stage, its contract and guidance, and its versioning rules are in [the specification](docs/specification.md#2-stage).

A Stage is not an agent. A frontier model, specialized model, small language model, script, API, or human review can implement a Stage. The implementation can change when it continues to meet the Stage contract and acceptance criteria.

| Mode | Use |
| --- | --- |
| `exploratory` | Discover a production method or resolve an open problem. |
| `adaptive` | Select methods for a defined transformation. |
| `guided` | Follow a structured process. |
| `deterministic` | Run a known transformation with code or an API. |

## Skill

A Skill packages reusable instructions, knowledge, examples, validations, and an interface to any external capability it needs. A capability is not a separate AI Factory Definition entity. A runtime implements external tools, models, code, and provider configuration outside this repository.

```yaml
id: outline.structure
version: 1.0.0
description: Arrange points into an ordered outline with one idea per section.
implementation:
  type: instructional
  entrypoint: SKILL.md
```

A Stage owns a production result. A Skill enables work needed to produce that result. For example, `outline.structure` can support report, presentation, and proposal Stages without knowing the complete Line.

The difference between a Stage and a Skill, and the test that separates them, are in [the specification](docs/specification.md#5-stage-and-skill).

## Artifact

An Artifact is any materialized production input or output. It can be a document, structured data, image, video, audio file, source code, dataset, model weight, report, package, or verifiable external reference.

```yaml
id: plan
version: 1.0.0
description: Structure of a deliverable.
format: json
contract:
  required_fields:
    - content
```

Artifact definitions describe a reusable type and contract. Artifact instances represent a concrete result. The [Factory Operations contract](docs/operations.md) defines the instance and evidence record formats.

An Artifact can act as an input, intermediate result, output, reference, or evidence. These are contextual roles. A brief can be the output of a research Line and the input of report, presentation, and evaluation Lines without changing its type.

Business output, product, and deliverable are not separate AI Factory Definition entities. Materialized results are Artifacts. See the [Business Output Model](docs/business-output.md).

## Composition

Artifacts connect Lines in several patterns.

```text
Sequential:  Line A → Artifact A → Line B → Artifact B

Parallel:    Brief → Report Line
                   → Presentation Line
                   → Summary Line

Convergent:  Style Guide ─────┐
             Product Profile ─┼── Campaign Line → Campaign
             Market Research ─┘
```

Factories can also compose across domains. A Research Report can feed a Publishing Factory and a Marketing Factory without either Factory depending on the other's runtime.

## Use cases

A use case is a concrete application of AI Factory to a business domain: a complete Factory, its document, its scenarios and its tests. It shows that the architecture applies, and it is the evidence for changing the architecture. A Factory is defined by the business value it produces, not by the technology it uses. A use case never redefines a universal rule. The [use case standard](docs/use-cases/README.md) gives the structure, and the [template](docs/use-cases/TEMPLATE.md) is the starting point.

| Use case | Status | Document | What it shows |
| --- | --- | --- | --- |
| Web Factory (`web`) | Complete, validated for representability | [web.md](docs/use-cases/web.md) | A persistent business asset, a company's digital presence, built, maintained and evolved by finite Lines that connect through Artifacts. Its size is in the [use case document](docs/use-cases/web.md#web-factory-metrics). |
| GTM, Media, Software | Candidates, next. GTM is [evaluated](docs/architecture/evaluation-gtm-factory.md) | [candidates.md](docs/use-cases/candidates.md) | Producing the inputs of another Factory and per-element production (GTM), per-element production (Media), incremental production with dependencies (Software). |
| Knowledge, Research, Education, Marketing | Candidates, later | [candidates.md](docs/use-cases/candidates.md) | See the document. |

What the use cases revealed is in the [gap register](docs/architecture/gap-register.md), the [architecture decisions](docs/architecture/decisions.md), the [validation report](docs/architecture/validation-report.md) and the [proposal for 0.8.0](docs/architecture/proposal-0.8.0.md).

## Lifecycle

AI Factory separates Factory Engineering, Factory Operations, and Factory Evolution. They are lifecycle responsibilities, not models. See [core-domain.md](docs/core-domain.md#lifecycle-responsibilities).

| Responsibility | Purpose |
| --- | --- |
| Factory Engineering | Discover, experiment, validate, codify, and release production definitions. |
| Factory Operations | Create and control Runs that execute approved Line definitions and produce Artifact instances. |
| Factory Evolution | Use operational evidence to improve definitions, contracts, Skills, and execution strategies. |

```text
Factory Engineering → production definitions → Factory Operations
        ↑                                             │
        └──────── operational evidence ← production Artifacts
```

Engineering produces definitions, Skills, contracts, test suites, experiment results, and benchmark reports. Operations select the least costly strategy that meets measured quality, safety, and reliability requirements. Evidence includes quality reports, cost records, failure reports, benchmark results, and human feedback.

Factory Operations controls Run state and transitions. A Stage implementation can produce an Artifact or return an error, but it does not authorize a Run to advance, retry, or conclude. Operations applies the Line contract, acceptance criteria, and operational policies to make those decisions.

## Factory operation cycle

The Factory Specification defines the approved production method. Factory Operations creates a Run for one request and controls the execution until the Run ends in `done` or `failed`.

```mermaid
flowchart LR
  subgraph Definition[AI Factory Definition]
    Specification[Factory Specification\nFactory · Line · Stage · Skill · Artifact]
  end

  subgraph Operations[Factory Operations]
    Inputs[Input Artifact instances] --> Run[Create Run]
    Specification --> Run
    Run --> Route[Intake and routing]
    Route --> Execute[Execute ready Stage]
    Execute --> Verify[Verify acceptance criteria]
    Verify -->|accepted| Record[Record Artifact instance and evidence]
    Record --> More{More ready Stages?}
    More -->|yes| Execute
    More -->|no| Release[Apply release policy]
    Verify -->|failed within recovery policy| Execute
    Verify -->|escalated| Human[Human decision]
    Human -->|accepted| Record
    Human -->|rejected| Failed[Run: failed]
    Verify -->|cannot recover| StageFailed[Stage execution: failed]
    StageFailed --> Failed
    Release -->|approved or not required| Done[Run: done]
    Release -->|rejected| Failed
  end
```

## Semantic evaluation capabilities

A Skill can combine deterministic validation, semantic evaluation, and human review when a Stage needs all three. These are implementation capabilities, not AI Factory Definition entities or new production primitives.

For example, a quality-assessment Skill can inspect a deliverable with deterministic checks, assess source fidelity with semantic evaluation, and request human review when the selected policy requires it. The Skill produces a report Artifact. Factory Operations uses that Artifact with the Stage acceptance criteria to continue, retry, or fail the Run.

An evaluator cannot change a Run or Stage-execution state. A decision model can implement part of a Skill without becoming part of the Factory Specification.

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
- Keep the Factory Specification model limited to its five entities.

## Factory Specification invariants

1. Every Factory declares a purpose and output Artifact types that its Lines produce.
2. Every operational Factory organizes one or more Lines.
3. Every Line declares at least one output Artifact and contains one or more Stages.
4. Every Stage declares output Artifacts, an objective, and acceptance criteria, and its input Artifacts when it consumes any.
5. A Stage can use zero, one, or multiple Skills.
6. Every Skill has a reusable responsibility independent of any single Stage, and its id never collides with a Stage id.
7. Artifacts can be reused across Stages, Lines, and Factories.
8. Production dependencies follow from the Artifacts each Stage consumes and produces.
9. Producer and consumer Artifact contracts are compatible.
10. Production results can be traced to their origin.
11. Production definitions have versions.
12. Execution implementations can change while preserving compatible contracts.
13. Validate a new production version before release.
14. Artifact reuse respects compatibility, freshness, quality, and permissions.

The [AI Factory Definition reference](docs/core-domain.md) defines the Factory Specification boundaries and versioning rules in more detail.

## Adoption strategy

Start from the specification and the Web Factory, then add the Media and Software use cases before 0.8.0. Keep runtime implementation in a separate repository or package.

| Phase | Objective |
| --- | --- |
| 01 | Define and validate Factory, Line, Stage, Skill, and Artifact contracts. |
| 02 | Define the Factory Operations contract for Runs, attempts, Artifact instances, evidence, and release decisions. |
| 03 | Have an Operations implementation record Stage executions and quality evidence. |
| 04 | Add an evaluator only after a specific production need, its inputs, outputs, and calibration method are defined. |
| 05 | Aggregate operational evidence in Factory Evolution and propose a new versioned Stage or Line definition. |

Operations never changes an approved definition during a Run. Factory Evolution proposes a new version from evidence. Factory Engineering validates and releases that version.

## References and license

Read [the reference material](docs/references.md) for contract, evaluation, observability, and risk-management resources. This repository is licensed under the [Apache License 2.0](LICENSE).
