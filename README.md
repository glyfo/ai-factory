# AI Factory

**Transform intelligence into reusable production systems.**

Version 0.7.3. Architecture specification: [docs/specification.md](docs/specification.md). The repository has one version, in [`VERSION`](VERSION). Read a released version from its tag, for example `v0.7.3`; `main` can be ahead of the latest release.

AI Factory is an architecture for designing and evolving AI-powered production systems. It turns validated production knowledge into reusable definitions, contracts, and Skills.

The architecture does not depend on a business domain, model provider, AI model, or execution runtime.

## Scope: a reference, not a runtime

This repository is a reference specification. It defines what a Factory is made of, how definitions are validated, and what a runtime must record. It contains no orchestration, model adapters, executables, or storage. A definition says what must be produced and accepted. A separate implementation decides how. The validator only checks that definitions are consistent. See the [use cases](#use-cases) for complete examples.

## AI Factory Definition

AI Factory has two separate concerns:

- **AI Factory Definition** describes a reusable Factory Specification.
- **Factory Operations** controls individual executions of that specification.

AI Factory Definition has five entities. Together, they describe what a Factory can produce and how its production process is specified. They do not describe an execution in progress.

| Entity | Responsibility | Example |
| --- | --- | --- |
| Factory | Organizes production around a purpose. | Media Factory |
| Line | Coordinates Stages that produce Artifacts. | Newsletter to Video |
| Stage | Transforms input Artifacts into output Artifacts. | Video Blueprint Design |
| Skill | Packages reusable knowledge or execution. | `story.structure` |
| Artifact | Materializes a production input or output. | `video-blueprint.json` |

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
Line: newsletter-to-video v1.0.0
  ├── Run: run-001
  ├── Run: run-002
  └── Run: run-003
```

The difference is deliberate. Factory, Line, Stage, Skill, and Artifact are reusable, versioned parts of a Factory Specification. A Run is a mutable execution instance created by Factory Operations.

## Factory

A Factory declares its purpose, output Artifact types, and available Lines. It declares what it produces, not how a runtime implements each operation.

```yaml
id: media
name: Media Factory
version: 0.2.0
purpose: Produce editorial and audiovisual content from validated source material.
outputs:
  - video
  - thumbnail
  - subtitles
  - video-package
lines:
  - newsletter-to-video
```

Factories can organize media, software, marketing, sales, research, education, finance, or another domain. Factories exchange Artifacts through compatible contracts and do not expose their internal implementation.

## Line

A Line coordinates one or more Stages to produce declared Artifacts. Its Stages can run sequentially, in parallel, or after several branches converge.

```yaml
id: newsletter-to-video
version: 1.0.0

input_artifacts:
  - newsletter
  - brand-profile
  - production-profile

output_artifacts:
  - video
  - thumbnail
  - subtitles
  - video-package

stages:
  - content.extract
  - video.blueprint.design
  - assets.produce
  - assets.review
  - timeline.compose
  - quality.evaluate
  - video.render
  - thumbnail.generate
  - subtitles.generate
  - deliverables.package
```

A Line declares what it receives, what it delivers, and which Stages take part. It declares no edges. A Stage runs after the Stage that produces each of its input Artifacts, so order and parallelism follow from the Artifacts. If a Stage must run after another without consuming anything from it, an Artifact is missing. The validator rejects inputs with no provider or more than one, and cycles. `python3 scripts/validate_definitions.py --graph` prints the inferred graph of every Line.

## Stage

A Stage is the unit of production transformation. It declares an objective, input Artifacts, output Artifacts, execution mode, Skills, and acceptance criteria.

```yaml
id: video.blueprint.design
version: 1.1.0
objective: Create the narrative and video blueprint for one newsletter and production profile.

input_artifacts:
  - content-brief
  - brand-profile
  - production-profile

output_artifacts:
  - narrative
  - video-blueprint

execution:
  mode: adaptive

skills:
  - story.structure
  - visual.storytelling
  - brand.composition

acceptance:
  source-coverage: Every scene and narrative claim traces to a point in the content brief.
  brand-consistency: The visual style follows the brand profile.
  scene-completeness: Every scene states its subject, action, composition and duration.
```

The contract is the objective, the input and output Artifacts, and the acceptance criteria. Consumers depend on it. The Skills and the execution are guidance: an implementation can change them while it meets the contract. Acceptance maps a criterion id to one sentence. Every output is always validated against its Artifact contract, so that is not a criterion.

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
id: story.structure
version: 0.2.0
description: Structure content into beats with a beginning, development and close, each mapped to a source point.
implementation:
  type: instructional
  entrypoint: SKILL.md
```

A Stage owns a production result. A Skill enables work needed to produce that result. For example, `brand.composition` can support video, website, advertisement, and proposal Stages without knowing the complete Line.

| | Stage | Skill |
| --- | --- | --- |
| Answers | **What** transformation happens and what is accepted. | **How** to do a kind of work well. |
| Owns | Objective, Artifacts in and out, acceptance. | Instructions, knowledge, examples, code. |
| Knows | The Artifacts it consumes and produces. | A technique. Never which Line, Stage or Artifact uses it. |
| Named as | A production step: `video.render`. | A capability: `media.encoding`. |

Test: *if it is replaced, does the accepted output of the Line change?* Yes: Stage. No: Skill. A Skill never declares Artifacts or acceptance, and its id never collides with a Stage id.

## Artifact

An Artifact is any materialized production input or output. It can be a document, structured data, image, video, audio file, source code, dataset, model weight, report, package, or verifiable external reference.

```yaml
id: video-blueprint
version: 1.0.0
description: Structured production plan for a video.
format: json
contract:
  required_fields:
    - narrative
    - scenes
    - production_requirements
```

Artifact definitions describe a reusable type and contract. Artifact instances represent a concrete result. The [Factory Operations contract](docs/operations.md) defines the instance and evidence record formats.

An Artifact can act as an input, intermediate result, output, reference, or evidence. These are contextual roles. A newsletter can be the output of a research Line and the input of video, podcast, social, and evaluation Lines without changing its type.

Business output, product, and deliverable are not separate AI Factory Definition entities. Materialized results are Artifacts.

## Composition

Artifacts connect Lines in several patterns.

```text
Sequential:  Line A → Artifact A → Line B → Artifact B

Parallel:    Newsletter → Video Line
                        → Podcast Line
                        → Social Line

Convergent:  Brand Profile ──┐
             Product Profile ├── Campaign Line → Campaign
             Market Research ┘
```

Factories can also compose across domains. A Research Report can feed a Media Factory and a Marketing Factory without either Factory depending on the other's runtime.

## Reference production Line

The Media Factory implements `newsletter-to-video` v1.0.0 as a production graph. Update this diagram whenever the Line definition changes.

```mermaid
flowchart TD
  Newsletter --> Extract[content.extract]
  Extract --> Brief[Content Brief]
  Brief --> Blueprint[video.blueprint.design]
  Brand[Brand Profile] --> Blueprint
  Profile[Production Profile] --> Blueprint
  Blueprint --> Narrative[Narrative]
  Blueprint --> VideoBlueprint[Video Blueprint]
  VideoBlueprint --> Produce[assets.produce]
  Brand --> Produce
  Produce --> AssetSet[Asset Set]
  AssetSet --> Review[assets.review]
  Review --> ApprovedAssets[Approved Asset Set]
  VideoBlueprint --> Compose[timeline.compose]
  ApprovedAssets --> Compose
  Compose --> Timeline
  VideoBlueprint --> Quality[quality.evaluate]
  ApprovedAssets --> Quality
  Timeline --> Quality
  Quality --> QualityReport[Quality Report]
  Timeline --> Render[video.render]
  QualityReport --> Render
  Render --> Video
  Video --> Thumbnail[thumbnail.generate]
  Brand --> Thumbnail
  Thumbnail --> ThumbnailArtifact[Thumbnail]
  Video --> Subtitles[subtitles.generate]
  Narrative --> Subtitles
  Subtitles --> SubtitlesArtifact[Subtitles]
  Video --> Package[deliverables.package]
  ThumbnailArtifact --> Package
  SubtitlesArtifact --> Package
  QualityReport --> Package
  Package --> VideoPackage[Video Package]
```

The final video and each intermediate Artifact can feed another Line.

## Use cases

Complete examples that show how to model a real production system with the five entities. They are definitions and documentation only.

| Use case | Factory | Shows |
| --- | --- | --- |
| [Newsletter to video](#reference-production-line) | `media` | One Line with a human gate, a quality gate and a delivery package. |
| [Produce and maintain a company website](docs/use-cases/website.md) | `web` | Three Lines connected by Artifacts: build, change, audit. Stage, Skill and Artifact reuse across Lines and Factories. |

## Lifecycle

AI Factory separates Factory Engineering, Factory Operations, and Factory Evolution.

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

For example, `quality.evaluate` can inspect a timeline with deterministic checks, assess source fidelity or brand consistency with semantic evaluation, and request human review when the selected policy requires it. The Skill produces a `quality-report` Artifact. Factory Operations uses that Artifact with the Stage acceptance criteria to continue, retry, or fail the Run.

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

Start with the Media Factory, and use the Web Factory as a second reference. Keep runtime implementation in a separate repository or package.

| Phase | Objective |
| --- | --- |
| 01 | Define and validate Factory, Line, Stage, Skill, and Artifact contracts. |
| 02 | Define the Factory Operations contract for Runs, attempts, Artifact instances, evidence, and release decisions. |
| 03 | Have an Operations implementation record Stage executions and quality evidence. |
| 04 | Add an evaluator only after a specific production need, its inputs, outputs, and calibration method are defined. |
| 05 | Aggregate operational evidence in Factory Evolution and propose a new versioned Stage or Line definition. |

Operations never changes an approved definition during a Run. Factory Evolution proposes a new version from evidence. Factory Engineering validates and releases that version.

## Repository layout

```text
ai-factory/
├── factories/       Factory, Line, and Stage definitions
├── skills/          Reusable Skill definitions and instructions
├── artifacts/       Artifact type definitions and contracts
├── schemas/         JSON Schema contracts for definitions and Operations records
├── docs/            Definition and Operations-contract references
│   ├── specification.md   The normative specification
│   └── use-cases/   Reference use cases
├── VERSION          The single repository version
├── scripts/         Definition validator
└── tests/           Validation tests
```

This repository does not contain a runtime. It does not contain orchestration, model adapters, generated Artifact instances, Run storage, or provider configuration. A separate Factory Operations repository or package implements those concerns against these contracts.

## Validate the repository

The repository requires Python 3.10 or later and has no runtime dependencies.

```bash
python3 scripts/validate_definitions.py
python3 -m unittest discover -s tests -v
```

To add a Factory, define its Artifact types, create the Factory and Line definitions, define their Stages and Skills, then run both checks. Read [the contribution guide](CONTRIBUTING.md) before opening a pull request.

## References and license

Read [the reference material](docs/references.md) for contract, evaluation, observability, and risk-management resources. This repository is licensed under the [Apache License 2.0](LICENSE).
