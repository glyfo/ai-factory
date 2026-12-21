# Factory Operations contract

Status: the contract of the Factory Operations model. The record formats are normative through the schemas `run`, `stage-execution`, `attempt`, `artifact-instance` and `evidence` in `spec/schemas/`. The responsibilities below are requirements for an implementation, not capabilities of this repository.

This reference defines the boundary between the Factory Definition model and an Operations implementation. It does not define a runtime, storage layout, command, provider, or orchestration engine.

Factory Operations creates Artifact instances and Evidence records. These records support traceability, release decisions, and Factory Evolution. They are not entities of the Factory Definition model.

## Contract and implementation

| | Operations contract | Operations implementation |
| --- | --- | --- |
| What it is | What must be recorded, decided and kept. | The software and people that do it. |
| Where | This document, the schemas, [stage-contract.md](stage-contract.md) and [observability.md](observability.md). | Outside this repository. |
| Examples | A Run has one lifecycle. A stale baseline is refused. A failed publication leaves the previous release in place. | A scheduler, a store, a queue, a model provider, a restore script. |
| Status here | Specified. | Not present. Nothing is implemented in this repository. |

A requirement that a use case lists for Operations is a documented requirement. It becomes an implemented capability only when an implementation exists, and an observed result only when the business has seen it. See [business-output.md](business-output.md#specified-implemented-observed).

## Run state

A Run is the operational record for one execution of a versioned Line. Its status is one of `requested`, `running`, `done`, or `failed`.

```yaml
id: run-001
factory: example
factory_version: 1.0.0
line: document-to-package
line_version: 1.0.0
status: running
wait_reason: plan_approval
definition_digest: 0000000000000000000000000000000000000000000000000000000000000000
inputs:
  - brief-001
started_at: 2026-12-03T11:00:00Z
```

`definition_digest` is the SHA-256 of the definitions the Run started with, so that a change of a definition during the Run can be detected (OPS-006). Every Run carries it (OPS-013). `inputs` lists the Artifact instances the Run started with. `started_at` and `ended_at` are timestamps. `cost` is optional, and a cost that is not known is absent and never zero. The record follows `spec/schemas/run.schema.json` (OPS-013).

`wait_reason` is optional. Its value is an approval reason such as `plan_approval` or `release_approval`, or `human_review`, when the Run needs a person before it can continue. A waiting Run remains `running`. `done` and `failed` are the only terminal Run states.

A Stage definition has no operational state. Its execution inside a Run moves from `pending` to `running`, then to `done` or `failed`. An unsuccessful attempt can retry while the recovery policy permits it. Operations records every attempt.

```json
{
  "run": "run-001",
  "stage": "plan.design",
  "stage_version": "1.0.0",
  "status": "done",
  "attempts": 2
}
```

A Stage execution follows `spec/schemas/stage-execution.schema.json`, and an Attempt follows `spec/schemas/attempt.schema.json` (OPS-013).

```json
{
  "run": "run-001",
  "stage": "plan.design",
  "number": 2,
  "executors": [
    {"executor": "logic", "result": "not_covered"},
    {"executor": "agent", "result": "review", "confidence": 0.64, "skills": ["outline.structure"]}
  ],
  "outcome": "accepted",
  "criteria": [{"id": "plan-covers-sections", "passed": true, "source": "deterministic"}],
  "inputs": ["brief-001"],
  "outputs": ["plan-001"],
  "started_at": "2026-12-03T11:05:00Z",
  "ended_at": "2026-12-03T11:06:10Z"
}
```

An executor entry has the fields of its executor: `confidence` only for an `agent`, and a `role` for a `human`. The outcome of an Attempt is `accepted`, `rejected` or `failed`. A cost or a token count that is not known is absent and never zero.

```text
Run                                  Stage execution
requested → running                  pending → running
              ├── done                           ├── done
              └── failed                         └── failed
```

A Run records the execution state, the attempts, the produced Artifact instances, the evidence, the cost, the duration and the final decision. A Line can have many Runs, and a Run never changes the Line. A Line is a reusable definition and does not become `done` or `failed`: its Runs do.

```text
Line: document-to-package v1.0.0
  ├── Run: run-001
  ├── Run: run-002
  └── Run: run-003
```

A release decision is a final operational gate and not a Run status. If release is required, approval moves the Run to `done` and rejection moves it to `failed`.

## Operation cycle

The factory definition describes the approved production method. Factory Operations creates a Run for one request and controls the execution until the Run ends in `done` or `failed`.

```mermaid
flowchart LR
  subgraph Definition[Factory definition]
    Specification[Factory definition\nFactory · Line · Stage · Skill · Artifact]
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

## Human gate output

A person who approves a draft supplies the approved Artifact, or the draft is carried forward unchanged. Either way the output goes through its contract, so a gate whose output adds fields that the input does not have (an approver, a version) has the person supply them (OPS-014).

## Artifact instances

An Artifact definition describes a reusable type and contract. An Artifact instance records one produced result.

```yaml
id: plan-001
type: plan
type_version: 1.0.0
location: artifacts://run-001/plan.json
produced_by:
  factory_version: 1.0.0
  line: document-to-package
  stage: plan.design
  run: run-001
validation:
  status: passed
```

Instances follow `spec/schemas/artifact-instance.schema.json` (OPS-007).

The origin, `produced_by`, has four forms, and an Artifact that no Factory produced is recorded as what it is (PKG-013). A Run, a Line and a Stage are never invented for it.

| Origin | Fields | Meaning |
| --- | --- | --- |
| Factory | `factory_version`, `line`, `stage`, `run` | A Factory execution produced it. |
| Direct | `kind: direct`, `producer` | A person, a model or a program produced it from the contract. |
| Imported | `kind: imported`, `source` | It was made elsewhere and brought in. |
| Unknown | `kind: unknown` | The origin is not known and stays unknown. |

An instance can carry `digest`, the content digest of an [Artifact package](artifact-package.md), as `algorithm: sha256` and a `value`. This makes the content digest option of OPS-007 checkable.

### Artifact exchange

Stages exchange references and not content (OPS-008). A Run carries the instance `id` and `location` of each Artifact, and a consumer Stage resolves the location when it needs the content.

- A reference is immutable. A changed result is a new instance, never an overwritten one. A human `edit` follows the same rule.
- Run state and Attempts hold references and validation status, not Artifact content. A large file and a small JSON file weigh the same in the Run.
- Whether a consumer accepts an instance is set by OPS-009.

## Evidence records

Evidence can record quality, cost, failures, benchmarks, and human feedback. Evidence a Stage produces, such as a review report, is an Artifact in the Factory Definition model. Evidence Operations records, such as cost, attempt results and feedback, is an Operations record, like a Run. It is not a Core Domain entity. `spec/schemas/evidence.schema.json` gives Operations a consistent record format.

```yaml
id: review-report-001
artifact: plan-001
kind: quality_report
recorded_at: 2026-12-03T12:00:00Z
location: artifacts://run-001/review-report.json
```

An Evidence record has one target: an Artifact instance (`artifact`) or an Attempt (`attempt`), named by its Run, Stage and number. A rejected or failed Attempt usually produces no Artifact instance, so it can only be the target itself: its Evidence, such as a `failure_report` or the feedback of a person, names the Attempt and MUST NOT name an Artifact instance that the Attempt did not produce. [Feedback](observability.md#feedback) may add a `rating` on a declared scale, the `author` (a role or an evaluator, never a personal identity), the `source` and a `comment`.

```json
{
  "id": "feedback-001",
  "attempt": {"run": "run-001", "stage": "plan.design", "number": 2},
  "kind": "human_feedback",
  "recorded_at": "2026-12-03T12:05:00Z",
  "rating": {"value": 3, "scale": "1-5"},
  "author": "editor",
  "source": "human",
  "comment": "The plan misses the second section."
}
```

Use evidence to compare an implementation with a Stage's acceptance criteria. Promote a new definition only after the evidence supports its quality, security, and reliability requirements.

## Semantic evaluation as a Skill capability

A Skill can use deterministic validation, semantic evaluation, human review, or a combination of these capabilities. The capability produces evidence. It does not add an entity to the Factory Definition model and does not change Run or Stage-execution state.

For example, a quality-assessment Skill produces a report Artifact. It can combine measurable checks with semantic judgments about source fidelity or style consistency. Factory Operations applies the Stage acceptance criteria and recovery policy to the report, and the decision follows the Operations requirements in [the specification](specification.md#7-factory-operations-contract).

| Report result | Operations action | Stage execution | Run |
| --- | --- | --- | --- |
| `passed` | Accept the report. | `done` | Continue or become `done` after all required Stages finish. |
| `failed`, recoverable | Retry the Stage. | `running` | `running` |
| `inconclusive` | Request human review. | `running` | `running` with `wait_reason: human_review` |
| `failed`, not recoverable | Reject the result. | `failed` | `failed` |

## Compatibility

What a consumer checks before it accepts an instance, and what a producer keeps, is set by OPS-009. A breaking contract change is a major version, as the Stage versioning requirement says.
