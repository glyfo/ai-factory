# Observability

Status: draft, version 1. This reference defines what Factory Operations records so people can understand what happened in a Run, validate it, and improve a definition. It adds no entity to the Factory Definition model. It does not define a collector, storage layout, or visualization tool.

## Purpose

Observability answers three questions:

1. What happened in this Run, and why did it advance?
2. How does a Stage behave across many Runs?
3. Where did an Artifact come from, and what depends on it?

## Records

All records belong to Factory Operations. Every record references a definition by identifier and version.

```text
Run
 └─ Stage execution
     └─ Attempt            one attempt
```

| Record | Scope | Defined in |
| --- | --- | --- |
| Run | One execution of a versioned Line. | [Operations contract](operations.md) |
| Stage execution | One Stage inside a Run. | [Operations contract](operations.md) |
| Attempt | One attempt of a Stage execution. | [Stage contract](stage-contract.md) |
| Artifact instance | One produced result. | [Operations contract](operations.md) |
| Evidence | A quality, cost, failure, benchmark, or feedback record. | [Operations contract](operations.md) |

A retry creates a new Attempt in the same Stage execution. Records are append-only. A correction is a new record.

## Minimum content

| Record | It carries |
| --- | --- |
| Run | Factory, Line, and their versions; status; `wait_reason`; input Artifact instances; start, end, total cost. |
| Stage execution | Stage and version; status; number of attempts. |
| Attempt | Attempt number; ordered executor entries; verdict per criterion with its source; the Artifact instances read and produced; start, end, cost, tokens. |
| Executor entry | `executor`; `result` or `not_covered`; `reason`; `confidence` for an agent; Skills used; role for a human. |

Records hold Artifact references, never content, as defined in [Artifact exchange](operations.md#artifact-exchange).

## Feedback

Feedback is a judgment about an Attempt or an Artifact instance. It is Evidence, and follows `spec/schemas/evidence.schema.json`: the target is `attempt` or `artifact`, the score or label is `rating`, and the other fields have the names below.

| Field | Meaning |
| --- | --- |
| Target | An Attempt or an Artifact instance. |
| Score or label | A value on a declared scale. |
| Author | A role or an evaluator. Never a personal identity. |
| Source | `deterministic`, `semantic`, or `human`, as in [Verification](stage-contract.md#verification), which is a proposed extension. |
| Comment | Optional text. |

Feedback does not change a Run or Stage-execution state. Operations applies the acceptance criteria and recovery policy.

## Datasets and comparison

- A dataset is a set of confirmed Attempts of one Stage. An Attempt is confirmed when its outcome is verified correct.
- A comparison runs two versions of a Stage over the same dataset and reports agreement, coverage, cost, and disagreements.
- A dataset and a comparison are Artifacts. Factory Engineering produces and uses them to decide whether a Stage matures.

## Required views

An implementation must be able to answer from the records alone. The presentation is free.

| View | Question |
| --- | --- |
| By Run | What happened, in what order, who decided each part, and why did the Run advance, wait, retry, or fail? |
| By Stage across Runs | For a Stage version: acceptance rate, which criteria fail, share of work by executor, cost, and duration. |
| By Artifact | Backward lineage: which Stage, Run, inputs, and versions produced it. Forward lineage: which Stages consumed it. |

## Metrics from Attempts

| Metric | Reading |
| --- | --- |
| Acceptance rate | Share of attempts accepted, per Stage version. |
| Executor share | Share of entries by `logic`, `agent`, and `human`. A rising `logic` share shows maturity. |
| Fallback rate | Only when `fallback` is adopted (proposed). Share of attempts where the first executor did not resolve the case. A high rate says the first executor does not cover the cases. |
| Criterion failure | Which acceptance criterion fails most, with its verification source when `verification` is adopted (proposed). |
| Cost and duration | Per attempt, Stage version, and Run. |

## Export

Records map to OpenTelemetry traces. The definition never references tracing; it contributes only ids and versions.

| AI Factory record | OpenTelemetry |
| --- | --- |
| Run | Trace, root span `run <line-id>` |
| Stage execution | Span `stage <stage-id>` |
| Attempt | Child span `attempt <n>` |
| Executor entry | Span event `executor.entry` |
| Skill use | Span `execute_tool <skill-id>` |
| Model and tool calls | GenAI semantic conventions (`gen_ai.*`), pinned version |
| Artifact instance produced | Span event `artifact.produced` |
| Artifact instance consumed | Span link to the producing span |
| Acceptance verdict | Span event `acceptance.verdict` |

| Attribute | On |
| --- | --- |
| `aif.factory.id`, `aif.factory.version`, `aif.line.id`, `aif.line.version`, `aif.run.id` | Run |
| `aif.stage.id`, `aif.stage.version` | Stage execution |
| `aif.attempt` | Attempt |
| `aif.executor`, `aif.executor.result`, `aif.executor.confidence` | `executor.entry` |
| `aif.artifact.id`, `aif.artifact.type`, `aif.artifact.digest` | `artifact.produced` |
| `aif.criterion.id`, `aif.criterion.passed` | `acceptance.verdict` |
| `aif.criterion.source` | `acceptance.verdict`, only when `verification` is adopted |

The OpenTelemetry GenAI semantic conventions are in Development status. A runtime records the version it emits.

## Boundaries

- The definition never contains Run, Attempt, or feedback records.
- Observability does not decide. The decision belongs to Operations, as the Operations requirements in [the specification](specification.md#7-factory-operations-contract) say.
- Provider-specific tracing stays in the implementation, not in the definition.
