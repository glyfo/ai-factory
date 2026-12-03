# AI Factory

**Transform intelligence into reusable production systems.**

Version 0.6.0. Architecture proposal.

AI Factory is an architecture for designing, building, executing, and evolving AI-powered production systems. It uses advanced intelligence to discover a production method, turns validated knowledge into definitions and Skills, and runs known work with the least costly strategy that meets its requirements.

The architecture does not depend on a business domain, model provider, AI model, or execution runtime.

## AI Factory Definition

AI Factory has two separate concerns:

- **AI Factory Definition** describes a reusable Factory Specification.
- **Factory Operations** controls individual executions of that specification.

AI Factory Definition has five entities. Together, they describe what a Factory can produce and how its production process is specified. They do not describe an execution in progress.

| Entity | Responsibility | Example |
| --- | --- | --- |
| Factory | Organizes production around a purpose. | Media Factory |
| Line | Coordinates Stages that produce Artifacts. | Newsletter to Video |
| Stage | Transforms input Artifacts into output Artifacts. | Storyboard Design |
| Skill | Packages reusable knowledge or execution. | `motion.image` |
| Artifact | Materializes a production input or output. | `storyboard.json` |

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
Line: newsletter-to-video v0.1.0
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
version: 0.1.0
purpose: Produce editorial and audiovisual content.
outputs:
  - newsletter
  - video
  - thumbnail
  - subtitles
lines:
  - newsletter-to-video
```

Factories can organize media, software, marketing, sales, research, education, finance, or another domain. Factories exchange Artifacts through compatible contracts and do not expose their internal implementation.

## Line

A Line coordinates one or more Stages to produce declared Artifacts. It can run Stages sequentially, in parallel, conditionally, or after several branches converge.

```yaml
id: newsletter-to-video
version: 0.1.0
inputs:
  - newsletter
  - brand-profile
outputs:
  - video
  - thumbnail
  - subtitles
stages:
  - content.extract
  - narrative.design
  - storyboard.design
  - assets.generate
  - motion.generate
  - audio.generate
  - video.compose
  - video.render
  - thumbnail.generate
  - subtitles.generate
```

Stages declare `depends_on` for an explicit production graph. A Stage can declare `when` when an execution condition applies. The validator rejects dependencies outside the Line and dependency cycles.

## Stage

A Stage is the unit of production transformation. It declares an objective, inputs, outputs, execution strategy, Skills, dependencies, and acceptance criteria.

```yaml
id: storyboard.design
version: 0.1.0
objective: Transform a narrative and brand profile into visual scenes.
inputs:
  - narrative
  - brand-profile
outputs:
  - storyboard
execution:
  mode: adaptive
skills:
  - visual.storytelling
  - brand.composition
depends_on:
  - narrative.design
acceptance:
  - schema-valid
  - narrative-consistency
  - brand-consistency
  - scene-completeness
```

A Stage is not an agent. A frontier model, specialized model, small language model, script, API, or human review can implement a Stage. The implementation can change when it continues to meet the Stage contract and acceptance criteria.

| Mode | Use |
| --- | --- |
| `exploratory` | Discover a production method or resolve an open problem. |
| `adaptive` | Select methods for a defined transformation. |
| `guided` | Follow a structured process. |
| `deterministic` | Run a known transformation with code or an API. |

## Skill

A Skill packages reusable instructions, knowledge, code, models, tools, examples, validations, or a combination of them. A Skill can be instructional, executable, or hybrid. A capability is not a separate AI Factory Definition entity. An executable capability belongs in, or is referenced by, a Skill.

```yaml
id: motion.image
version: 0.1.0
description: Animate a static image according to a motion specification.
implementation:
  type: executable
  entrypoint: run.py
```

A Stage owns a production result. A Skill enables work needed to produce that result. For example, `brand.composition` can support video, advertisement, presentation, and proposal Stages without knowing the complete Line.

## Artifact

An Artifact is any materialized production input or output. It can be a document, structured data, image, video, audio file, source code, dataset, model weight, report, package, composite package, or verifiable external reference.

```yaml
id: storyboard
version: 0.1.0
description: Structured visual representation of a narrative.
format: json
contract:
  required_fields:
    - scenes
    - visual_style
```

Artifact definitions describe a reusable type and contract. Artifact instances represent a concrete result. The [operations reference](docs/operations.md) defines the instance and evidence record formats.

An Artifact can act as an input, intermediate result, output, reference, or evidence. These are contextual roles. A newsletter can be the output of a research Line and the input of video, podcast, social, and evaluation Lines without changing its type.

A composite Artifact can group related Artifacts.

```yaml
id: youtube-package
components:
  - video
  - thumbnail
  - subtitles
  - description
```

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

The Media Factory implements `newsletter-to-video` as a production graph.

```text
Newsletter
    │
content.extract
    │
Content Brief
    │
narrative.design
    │
Narrative
 ┌──┴───────────────────┐
 │                      │
storyboard.design   audio.generate
 │                      │
assets.generate         Voice Audio
 │
image + motion specification
 │
motion.generate
 │
Video Clip
 └──────────┬───────────┘
            │
       video.compose
            │
         Timeline
            │
        video.render
            │
         Video
        ┌───┴────┐
thumbnail.generate  subtitles.generate
```

The final video and each intermediate Artifact can feed another Line.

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

1. Every Factory declares a purpose and expected output Artifact types.
2. Every operational Factory organizes one or more Lines.
3. Every Line declares at least one output Artifact and contains one or more Stages.
4. Every Stage declares required inputs, outputs, an objective, and acceptance criteria.
5. A Stage can use zero, one, or multiple Skills.
6. Every Skill has a reusable responsibility.
7. Artifacts can be reused across Stages, Lines, and Factories.
8. Production dependencies are explicit.
9. Producer and consumer Artifact contracts are compatible.
10. Production results can be traced to their origin.
11. Production definitions have versions.
12. Execution implementations can change while preserving compatible contracts.
13. Validate a new production version before release.
14. Artifact reuse respects compatibility, freshness, quality, and permissions.

The [AI Factory Definition reference](docs/core-domain.md) defines the Factory Specification boundaries and versioning rules in more detail.

## Implementation strategy

Start with the Media Factory and validate production requirements before adding platform abstractions.

| Phase | Objective |
| --- | --- |
| 01 | Define the five Factory Specification entities and their contracts. |
| 02 | Implement and validate the Newsletter to Video Line. |
| 03 | Build reusable native Skills. |
| 04 | Evaluate Artifact contracts and Stage acceptance criteria. |
| 05 | Compare execution strategies, quality, and cost. |
| 06 | Use operations evidence to evolve production definitions. |

The architecture and execution economics require experimental validation. Do not add a platform abstraction before a production requirement supports it.

## Repository layout

```text
ai-factory/
├── factories/       Factory, Line, and Stage definitions
├── skills/          Reusable instructions and executable integrations
├── artifacts/       Artifact type definitions and contracts
├── schemas/         JSON Schema contracts for definitions and operations records
├── docs/            Domain, operations, reference, and planning documents
├── scripts/         Local validation
└── tests/           Validation tests
```

Runtime infrastructure, orchestration, generated Artifact instances, and storage remain outside this repository. Each runtime can organize those concerns independently.

## Validate the repository

The repository requires Python 3.10 or later and has no runtime dependencies.

```bash
python3 scripts/validate_definitions.py
python3 -m unittest discover -s tests -v
```

To add a Factory, define its Artifact types, create the Factory and Line definitions, define their Stages and Skills, then run both checks. Read [the contribution guide](CONTRIBUTING.md) before opening a pull request.

## Relationship with Atom

AI Factory defines production. Atom can provide technical operations through a compatible Skill interface. A Skill can call Atom without making AI Factory Definition depend on Atom's internal architecture.

## References and license

Read [the reference material](docs/references.md) for contract, evaluation, observability, and risk-management resources. This repository is licensed under the [Apache License 2.0](LICENSE).
