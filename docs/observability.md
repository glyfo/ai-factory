# Observability

Status: draft, version 1. This reference defines what Factory Operations records so people can understand what happened in a Run, validate it, and improve a definition. It adds no entity to AI Factory Definition. It does not define a collector, storage layout, or visualization tool.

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
     └─ Trace            one attempt
```

| Record | Scope | Defined in |
| --- | --- | --- |
| Run | One execution of a versioned Line. | [Operations contract](operations.md) |
| Stage execution | One Stage inside a Run. | [Operations contract](operations.md) |
| Trace | One attempt of a Stage execution. | [Stage contract](stage-contract.md) |
| Artifact instance | One produced result. | [Operations contract](operations.md) |
| Evidence | A quality, cost, failure, benchmark, or feedback record. | [Operations contract](operations.md) |

A retry creates a new Trace in the same Stage execution. Records are append-only. A correction is a new record.

## Minimum content

| Record | It carries |
| --- | --- |
| Run | Factory, Line, and their versions; status; `wait_reason`; input Artifact instances; start, end, total cost. |
| Stage execution | Stage and version; status; number of attempts; skip reason when `when` was false. |
| Trace | Attempt number; ordered executor entries; verdict per criterion with its source; the Artifact instances read and produced; start, end, cost, tokens. |
| Executor entry | `executor`; `result` or `not_covered`; `reason`; `confidence` for an agent; Skills used; pinned model for an agent; role for a human. |

Records hold Artifact references, never content, as defined in [Artifact exchange](operations.md#artifact-exchange).

## Feedback

Feedback is a judgment about a Trace or an Artifact instance. It is Evidence.

| Field | Meaning |
| --- | --- |
| Target | A Trace or an Artifact instance. |
| Score or label | A value on a declared scale. |
| Author | A role or an evaluator. Never a personal identity. |
| Source | `deterministic`, `semantic`, or `human`, as in [Acceptance and verification](stage-contract.md#acceptance-and-verification). |
| Comment | Optional text. |

Feedback does not change a Run or Stage-execution state. Operations applies the acceptance criteria and recovery policy.

## Datasets and comparison

- A dataset is a set of confirmed Traces of one Stage. A Trace is confirmed when its outcome is verified correct.
- A comparison runs two versions of a Stage over the same dataset and reports agreement, coverage, cost, and disagreements.
- A dataset and a comparison are Artifacts. Factory Engineering produces and uses them to decide whether a Stage matures.

## Required views

An implementation must be able to answer from the records alone. The presentation is free.

| View | Question |
| --- | --- |
| By Run | What happened, in what order, who decided each part, and why did the Run advance, wait, retry, or fail? |
| By Stage across Runs | For a Stage version: acceptance rate, which criteria fail, share of work by executor, fallback rate, cost, and duration. |
| By Artifact | Backward lineage: which Stage, Run, inputs, and versions produced it. Forward lineage: which Stages consumed it. |

## Metrics from the Trace

| Metric | Reading |
| --- | --- |
| Acceptance rate | Share of attempts accepted, per Stage version. |
| Executor share | Share of entries by `logic`, `agent`, and `human`. A rising `logic` share shows maturity. |
| Fallback rate | Share of attempts where the first executor did not resolve the case. A high rate says the first executor does not cover the cases. |
| Criterion failure | Which acceptance criterion fails most, with its verification source. |
| Cost and duration | Per attempt, Stage version, and Run. |

## Export

Records should map to OpenTelemetry traces. A Run is the root trace, a Stage execution is a child span, and a Trace is a span of one attempt with executor entries as events. Definition identifiers and versions are attributes. This mapping is guidance. An implementation can use another format that keeps the same fields.

## Boundaries

- The definition never contains Run, Trace, or feedback records.
- Observability does not decide. Only Operations decides whether a Run continues, retries, completes, or fails.
- Provider-specific tracing stays in the implementation, not in the definition.
