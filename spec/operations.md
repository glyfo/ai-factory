# Factory Operations contract

Status: the contract of the Factory Operations model. The record formats are normative through `spec/schemas/artifact-instance.schema.json` and `spec/schemas/evidence.schema.json`. The responsibilities below are requirements for an implementation, not capabilities of this repository.

This reference defines the boundary between AI Factory Definition and an Operations implementation. It does not define a runtime, storage layout, command, provider, or orchestration engine.

Factory Operations creates Artifact instances and Evidence records. These records support traceability, release decisions, and Factory Evolution. They are not AI Factory Definition entities.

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
line: document-to-package
line_version: 1.0.0
status: running
wait_reason: plan_approval
```

`wait_reason` is optional. Its value is an approval reason such as `plan_approval` or `release_approval`, or `human_review`, when the Run needs a person before it can continue. A waiting Run remains `running`. `done` and `failed` are the only terminal Run states.

A Stage definition has no operational state. Its execution inside a Run moves from `pending` to `running`, then to `done` or `failed`. An unsuccessful attempt can retry while the recovery policy permits it. Operations records every attempt.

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

Validate instances against `spec/schemas/artifact-instance.schema.json`. Store an immutable location or a content digest with each instance.

### Artifact exchange

Stages exchange Artifact instance references, never content. A Run carries the instance `id` and `location` of each Artifact. A consumer Stage resolves the location when it needs the content.

- A reference is immutable. A changed result is a new instance, never an overwritten one. A human `edit` follows the same rule.
- Run state and Attempts hold references and validation status, not Artifact content. A large file and a small JSON file weigh the same in the Run.
- A consumer accepts an instance only when its type, contract version, and validation status meet the consumer's requirements.

## Evidence records

Evidence can record quality, cost, failures, benchmarks, and human feedback. Evidence a Stage produces, such as a review report, is an Artifact in AI Factory Definition. Evidence Operations records, such as cost, attempt results and feedback, is an Operations record, like a Run. It is not a Core Domain entity. `spec/schemas/evidence.schema.json` gives Operations a consistent record format.

```yaml
id: review-report-001
artifact: plan-001
kind: quality_report
recorded_at: 2026-12-03T12:00:00Z
location: artifacts://run-001/review-report.json
```

Use evidence to compare an implementation with a Stage's acceptance criteria. Promote a new definition only after the evidence supports its quality, security, and reliability requirements.

## Semantic evaluation as a Skill capability

A Skill can use deterministic validation, semantic evaluation, human review, or a combination of these capabilities. The capability produces evidence. It does not add an entity to AI Factory Definition and does not change Run or Stage-execution state.

For example, a quality-assessment Skill produces a report Artifact. It can combine measurable checks with semantic judgments about source fidelity or style consistency. Factory Operations applies the Stage acceptance criteria and recovery policy to the report. Operations alone decides whether a Stage execution or Run continues, retries, completes, or fails.

| Report result | Operations action | Stage execution | Run |
| --- | --- | --- | --- |
| `passed` | Accept the report. | `done` | Continue or become `done` after all required Stages finish. |
| `failed`, recoverable | Retry the Stage. | `running` | `running` |
| `inconclusive` | Request human review. | `running` | `running` with `wait_reason: human_review` |
| `failed`, not recoverable | Reject the result. | `failed` | `failed` |

## Compatibility

Consumers accept an Artifact only when its type and compatible contract version meet the consumer's declared requirements. A breaking contract change creates a new major version. A producer must retain provenance and validation status so that consumers can decide whether to reuse an existing instance.
