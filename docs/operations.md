# Factory Operations contract

This reference defines the boundary between AI Factory Definition and an Operations implementation. It does not define a runtime, storage layout, command, provider, or orchestration engine.

Factory Operations creates Artifact instances and Evidence records. These records support traceability, release decisions, and Factory Evolution. They are not AI Factory Definition entities.

## Run state

A Run is the operational record for one execution of a versioned Line. Its status is one of `requested`, `running`, `done`, or `failed`.

```yaml
id: run-001
factory: media
line: newsletter-to-video
line_version: 1.0.0
status: running
wait_reason: asset_approval
```

`wait_reason` is optional. Its value is `asset_approval`, `release_approval`, or `human_review` when the Run needs a person before it can continue. A waiting Run remains `running`. `done` and `failed` are the only terminal Run states.

A Stage definition has no operational state. Its execution inside a Run moves from `pending` to `running`, then to `done` or `failed`. An unsuccessful attempt can retry while the recovery policy permits it. Operations records every attempt.

## Artifact instances

An Artifact definition describes a reusable type and contract. An Artifact instance records one produced result.

```yaml
id: video-blueprint-001
type: video-blueprint
type_version: 1.0.0
location: artifacts://run-001/video-blueprint.json
produced_by:
  factory_version: 0.1.0
  line: newsletter-to-video
  stage: video.blueprint.design
  run: run-001
validation:
  status: passed
```

Validate instances against `schemas/artifact-instance.schema.json`. Store an immutable location or a content digest with each instance.

### Artifact exchange

Stages exchange Artifact instance references, never content. A Run carries the instance `id` and `location` of each Artifact. A consumer Stage resolves the location when it needs the content.

- A reference is immutable. A changed result is a new instance, never an overwritten one. A human `edit` follows the same rule.
- Run state and Attempts hold references and validation status, not Artifact content. A video and a small JSON file weigh the same in the Run.
- A consumer accepts an instance only when its type, contract version, and validation status meet the consumer's requirements.

## Evidence records

Evidence can record quality, cost, failures, benchmarks, and human feedback. Evidence a Stage produces, such as `quality-report`, is an Artifact in AI Factory Definition. Evidence Operations records, such as cost, attempt results and feedback, is an Operations record, like a Run. It is not a Core Domain entity. `schemas/evidence.schema.json` gives Operations a consistent record format.

```yaml
id: quality-report-001
artifact: video-blueprint-001
kind: quality_report
recorded_at: 2026-12-03T12:00:00Z
location: artifacts://run-001/quality-report.json
```

Use evidence to compare an implementation with a Stage's acceptance criteria. Promote a new definition only after the evidence supports its quality, security, and reliability requirements.

## Semantic evaluation as a Skill capability

A Skill can use deterministic validation, semantic evaluation, human review, or a combination of these capabilities. The capability produces evidence. It does not add an entity to AI Factory Definition and does not change Run or Stage-execution state.

For example, `quality.evaluate` produces a `quality-report` Artifact. It can combine measurable checks with semantic judgments about source fidelity, brand consistency, or scene suitability. Factory Operations applies the Stage acceptance criteria and recovery policy to the report. Operations alone decides whether a Stage execution or Run continues, retries, completes, or fails.

| Quality-report result | Operations action | Stage execution | Run |
| --- | --- | --- | --- |
| `passed` | Accept the report. | `done` | Continue or become `done` after all required Stages finish. |
| `failed`, recoverable | Retry the Stage. | `running` | `running` |
| `inconclusive` | Request human review. | `running` | `running` with `wait_reason: human_review` |
| `failed`, not recoverable | Reject the result. | `failed` | `failed` |

## Compatibility

Consumers accept an Artifact only when its type and compatible contract version meet the consumer's declared requirements. A breaking contract change creates a new major version. A producer must retain provenance and validation status so that consumers can decide whether to reuse an existing instance.
