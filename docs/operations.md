# Operations records

Factory Operations creates Artifact instances and Evidence records. These records support traceability, release decisions, and Factory Evolution. They are not additional Core Domain entities.

## Artifact instances

An Artifact definition describes a reusable type and contract. An Artifact instance records one produced result.

```yaml
id: storyboard-001
type: storyboard
type_version: 0.1.0
location: runs/run-001/storyboard.json
produced_by:
  factory_version: 0.1.0
  line: newsletter-to-video
  stage: storyboard.design
  run: run-001
validation:
  status: passed
```

Validate instances against `schemas/artifact-instance.schema.json`. Store an immutable location or a content digest with each instance.

## Evidence records

Evidence can record quality, cost, failures, benchmarks, and human feedback. Evidence is an Artifact in the Core Domain. `schemas/evidence.schema.json` gives operations a consistent record format.

```yaml
id: quality-report-001
artifact: storyboard-001
kind: quality_report
recorded_at: 2026-12-03T12:00:00Z
location: runs/run-001/quality-report.json
```

Use evidence to compare an implementation with a Stage's acceptance criteria. Promote a new definition only after the evidence supports its quality, security, and reliability requirements.

## Compatibility

Consumers accept an Artifact only when its type and compatible contract version meet the consumer's declared requirements. A breaking contract change creates a new major version. A producer must retain provenance and validation status so that consumers can decide whether to reuse an existing instance.
