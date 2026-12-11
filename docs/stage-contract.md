# Stage contract

Status: draft, version 1. This reference defines how a Stage executes, how it uses Skills, and what Operations records about one attempt. It adds no entity to AI Factory Definition. It does not define a runtime, provider, protocol, or storage layout.

## Principle

A Stage fixes the contract: inputs, outputs, and acceptance criteria. It does not fix the method. The method is the Stage's executor, and it can change in a new Stage version without changing the Line. A workflow encodes the method in its graph. A Stage keeps the method inside the Stage.

## Model

```text
Stage  →  executor (who acts)  →  skills (what it uses)
```

| Term | Meaning |
| --- | --- |
| Stage | The contract. Declares objective, inputs, outputs, acceptance, executor, and Skills. |
| Executor | The role that acts in a Stage: `logic`, `agent`, or `human`. A role, not an entity. |
| Skill | The reusable atom an executor uses. Passive: it never decides or advances a Stage. |
| Trace | The ordered list of executors that acted in one attempt, with the attempt's verdict. |

## Executor

```yaml
execution:
  mode: adaptive
  executor: agent
  model: pinned-model-placeholder
  fallback: human
skills:
  - evidence.patterns
```

| Field | Meaning | Values |
| --- | --- | --- |
| `mode` | How much freedom the executor has. | `exploratory`, `adaptive`, `guided`, `deterministic` |
| `executor` | Who acts in the Stage. | `logic`, `agent`, `human` |
| `model` | Pinned model for this Stage version. | Required when `executor` is `agent`. |
| `fallback` | Who acts when the executor cannot cover the case or is not confident. | `agent`, `human` |

All fields are optional. A Stage that declares none of them stays valid.

| Executor | Use |
| --- | --- |
| `logic` | Rules, tables, scripts, or APIs. Same input, same output. |
| `agent` | A model decides. Output can vary. |
| `human` | A person decides, in a named role. |

A hybrid Stage is `logic` with a `fallback`. It is not a separate executor.

## Executor and Skills

The Stage gives the executor its input Artifacts and its Skills. The executor uses the Skills to produce the output Artifacts. Operations then checks the acceptance criteria.

```text
input Artifacts ─▶ executor ─▶ output Artifacts ─▶ acceptance
                      ▲
                      │ uses
                    skills
```

| Executor | Receives Skills as | Who chooses which Skill |
| --- | --- | --- |
| `logic` | Fixed steps. It runs the listed Skills in list order. | Nobody. The Stage fixes the order. |
| `agent` | A menu. It reads instructional Skills as guidance and calls executable Skills as tools. | The agent. |
| `human` | A guide. The person follows an instructional Skill as a checklist. | The person, following the guide. |

The Skill type says how a Skill is consumed: `instructional` is read, `executable` is run, `hybrid` is both.

Rules:

- A Skill never decides, and never advances or concludes a Stage.
- Operations alone decides whether a Stage execution continues, retries, completes, or fails.
- A tool an agent calls is an executable Skill. A Skill encapsulates any external API.

## Acceptance and verification

`acceptance` lists the criteria a result must meet. Each criterion can declare who verifies it in an optional `verification` mapping.

```yaml
acceptance:
  - schema-valid
  - brand-consistency
  - scene-approval
verification:
  schema-valid: deterministic
  brand-consistency: semantic
  scene-approval: human
```

| Source | Meaning |
| --- | --- |
| `deterministic` | A rule, schema, or script decides. Same input, same verdict. |
| `semantic` | A model judges. The verdict can vary and carries a confidence. |
| `human` | A person judges, in a named role. |

Rules:

- Every key in `verification` is a criterion listed in `acceptance`.
- A criterion without an entry has an unspecified source. This keeps existing Stages valid.
- The verification source is independent of the executor. An `agent` Stage can have a `deterministic` criterion.
- Operations records the verdict of each criterion with its source in the Trace. A verdict without a source cannot be interpreted.

## Conditional execution

A Stage can declare `when` to run only if a condition on an input Artifact holds. One condition, no combinations.

```yaml
when:
  artifact: production-profile
  field: duration_seconds
  op: gt
  value: 60
```

| Field | Meaning |
| --- | --- |
| `artifact` | An input Artifact of the Stage. |
| `field` | A field of that Artifact's contract. |
| `op` | `eq`, `ne`, `lt`, `lte`, `gt`, `gte`, or `exists`. |
| `value` | A scalar. Omitted for `exists`. |

A Stage whose `when` is false is skipped, not failed. Operations records the skip in the Run. A skipped Stage produces no Artifacts, so a consumer that needs its output must not depend on it unconditionally. No current Stage uses `when`. A free-text `when` is not executable and is replaced by this form.

## Human gate

A gate is not a new entity. It is a Stage whose `executor` is `human`, or whose `fallback` is `human`.

```yaml
execution:
  mode: guided
  executor: human
skills:
  - release.review
```

| Aspect | Rule |
| --- | --- |
| Who | A role, never a person. The role comes from the Stage definition. |
| What the person receives | The Stage's input Artifacts and its instructional Skills as a checklist. |
| What the person can answer | `approve`, `reject`, or `edit`. |
| `approve` | The result is accepted as produced. |
| `reject` | The result is refused. Operations applies the recovery policy. |
| `edit` | The person produces a corrected Artifact instance. It is a new instance. The original is kept. Acceptance applies to the corrected instance. |
| Record | The Trace records the role, the answer, and the reason. |

While a gate waits, the Run stays `running` with a `wait_reason` from the [Operations contract](operations.md). The gate decides the result of its own Stage. Operations still decides whether the Run continues.

## Fallback

The fallback is a second executor. It acts only when the first cannot cover the case, or when an agent's confidence is too low to accept. Operations records both executors in the Trace. A fallback never changes the contract. The acceptance criteria apply to whichever executor produced the result.

## Trace

A Trace belongs to Factory Operations, not to the definition. One attempt has one Trace. A retry creates a new Trace in the same Stage execution.

```text
Run
 └─ Stage execution
     └─ Trace   (one attempt)
         ├─ executor: logic    result: not_covered
         ├─ executor: agent    result: review    confidence: 0.64    skills: policy.lookup
         └─ executor: human    result: reject    reason: policy lapsed
         verdict: accepted
```

Each Trace line records:

| Field | Meaning |
| --- | --- |
| `executor` | Who acted: `logic`, `agent`, or `human`. |
| `result` | What it produced, or `not_covered` when it could not resolve the case. |
| `reason` | Why, when it applies. |
| `confidence` | Only when the executor is `agent`. |
| `skills` | The Skills it used. |

A Trace shows how much of an attempt was logic, agent, and human work. Run, Stage execution, and Trace are Operations records. They follow the Run lifecycle in the [Operations contract](operations.md).

## Maturity

A Stage matures when evidence supports a more deterministic executor.

```text
exploratory (agent) → codifying → hybrid (logic + fallback) → deterministic (logic)
```

- Maturity changes only through a new Stage version.
- Moving from `executor: agent` to `executor: logic` with `fallback: agent` is a new Stage version.
- When acceptance falls, the Stage returns to the previous step in a new version.
- Traces are the evidence. A Trace that always ends in the fallback shows the first executor does not cover the cases.

## Versioning

| Change | Version |
| --- | --- |
| Executor, model, fallback, or Skills, with inputs, outputs, and acceptance unchanged | Minor or patch |
| Inputs, outputs, or acceptance criteria | Major |

This keeps the principle in [Contracts and versions](core-domain.md#contracts-and-versions): the contract tells a consumer what it receives, and the method behind it can change.

## Validation rules

For the validator, when the fields are present:

1. `executor: agent` requires `model`.
2. `executor: logic` or `human` does not allow `model`.
3. `fallback` differs from `executor`, and `human` has no fallback.
4. `mode: deterministic` requires `executor: logic`.
5. `executor: logic` requires at least one `executable` or `hybrid` Skill.

## Open points

- `docs/core-domain.md` says the Stage contract does not expose the model. This draft treats `model` as execution configuration pinned by Stage version. That sentence needs a rewrite.
- Not in version 1: several resolvers per Stage, ordered resolution, confidence thresholds, a reliability target, observed determinism metrics, and a link to a generated implementation Artifact.
- Schema changes are pending: `execution.executor`, `model`, `fallback`, the `verification` mapping, and `when` as an object instead of a string. The validator rules above are not implemented yet.
- `when` allows one condition. Combinations (`and`, `or`) and `in` with a list are not in version 1, because the restricted definition format has no inline lists.
- A human `edit` creates a new instance. Whether acceptance reruns on it, or the gate's `approve` covers it, is decided here as: acceptance reruns.
- Trace storage, event format, and the three views (by Run, by Stage across Runs, by Artifact) belong to a separate observability reference.
