# Stage contract

Status: draft, version 1. Adopted in 0.7.1: `execution.executor` and the acceptance mapping. Everything under "Proposed extensions" is not in the schema. This reference defines how a Stage executes, how it uses Skills, and what Operations records about one attempt. It adds no entity to the Factory Definition model. It does not define a runtime, provider, protocol, or storage layout.

## Principle

A Stage fixes the contract: inputs, outputs, and acceptance criteria. It does not fix the method. The method is the Stage's executor, and it can change in a new Stage version without changing the Line. A workflow encodes the method in its graph. A Stage keeps the method inside the Stage.

## Model

```text
Stage  →  executor (who acts)  →  skills (what it uses)
```

| Term | Meaning |
| --- | --- |
| Stage | The contract. Declares objective, input Artifacts, output Artifacts, acceptance, executor, and Skills. |
| Executor | The role that acts in a Stage: `logic`, `agent`, or `human`. A role, not an entity. |
| Skill | The reusable atom an executor uses. Passive: it never decides or advances a Stage. |
| Attempt | The ordered list of executors that acted in one attempt, with the attempt's verdict. |

## Executor

```yaml
execution:
  mode: guided
  executor: human
```

| Field | Meaning | Values |
| --- | --- | --- |
| `mode` | How much freedom the executor has. | `exploratory`, `adaptive`, `guided`, `deterministic` |
| `executor` | Who acts in the Stage. | `logic`, `agent`, `human` |

`executor` is optional. A Stage that does not declare it stays valid.

| Executor | Use |
| --- | --- |
| `logic` | Rules, tables, scripts, or APIs. Same input, same output. |
| `agent` | A model decides. Output can vary. |
| `human` | A person decides, in a named role. |

`mode: deterministic` with an `executor` requires `logic`.

## Acceptance

`acceptance` maps a criterion id to one sentence. The id is what Operations records. The sentence is what a person, model, or script evaluates.

```yaml
acceptance:
  style-consistency: The plan follows the style guide.
  scene-completeness: Every scene states its subject, action, composition and duration.
```

The rules for acceptance, including what is not a criterion, are in [the specification](specification.md#stage).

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

- Who decides that a Stage execution continues, retries, completes or fails is set by the Operations requirements in [the specification](specification.md#7-factory-operations-contract). A Skill never takes part in that decision.
- A tool an agent calls is an executable Skill. A Skill encapsulates any external API.
- A Stage is a production step and a Skill is a capability. The rule that separates them is in [the specification](specification.md#stage-and-skill).

## Human gate

A gate is not a new entity. It is a Stage whose `executor` is `human`.

```yaml
execution:
  mode: guided
  executor: human
```

| Aspect | Rule |
| --- | --- |
| Who | A role, never a person. The Attempt records the role that decided. A Stage definition has no role field. |
| What the person receives | The Stage's input Artifacts and its instructional Skills as a checklist, when it lists any. |
| What the person can answer | `approve`, `reject`, or `edit`. |
| `approve` | The result is accepted as produced. |
| `reject` | The result is refused. Operations applies the recovery policy. |
| `edit` | The person produces a corrected Artifact instance. It is a new instance. The original is kept. Acceptance applies to the corrected instance. |
| Record | The Attempt records the role, the answer, and the reason. |

While a gate waits, the Run stays `running` with a `wait_reason` from the [Operations contract](operations.md). The gate decides the result of its own Stage. Operations still decides whether the Run continues.

## Attempt

An Attempt belongs to Factory Operations, not to the definition. One attempt has one Attempt record. A retry creates a new Attempt in the same Stage execution. "Trace" is reserved for the OpenTelemetry meaning: the record of a whole Run (see [Observability](observability.md#export)).

```text
Run
 └─ Stage execution
     └─ Attempt   (one attempt)
         ├─ executor: logic    result: not_covered
         ├─ executor: agent    result: review    confidence: 0.64    skills: policy.lookup
         └─ executor: human    result: reject    reason: policy lapsed
         verdict: accepted
```

When a Stage does not declare its executor, DEF-017 gives the default. Each executor entry records:

| Field | Meaning |
| --- | --- |
| `executor` | Who acted: `logic`, `agent`, or `human`. |
| `result` | What it produced, `not_covered` when it could not resolve the case, or `refused` when acceptance refused an input and no executor ran (OPS-015). |
| `reason` | Why, when it applies. |
| `confidence` | Only when the executor is `agent`. |
| `skills` | The Skills it used. |

An Attempt shows how much of an attempt was logic, agent, and human work. Run, Stage execution, and Attempt are Operations records. They follow the Run lifecycle in the [Operations contract](operations.md).

## Versioning

The versioning rules are in [the specification](specification.md#stage). The consequence for the executor is that the method can change in a minor version while the contract stays the same, which is the principle in [Contracts and versions](models.md#contracts-and-versions).

## Proposed extensions

Not in the schema or the validator. The text is kept as a design draft.

### Model and fallback

```yaml
execution:
  mode: adaptive
  executor: agent
  model: pinned-model-placeholder
  fallback: human
```

| Field | Meaning | Values |
| --- | --- | --- |
| `model` | Pinned model for this Stage version. | Required when `executor` is `agent`. |
| `fallback` | Who acts when the executor cannot cover the case or is not confident. | `agent`, `human` |

A hybrid Stage is `logic` with a `fallback`. It is not a separate executor. The fallback is a second executor. It acts only when the first cannot cover the case, or when an agent's confidence is too low to accept. Operations records both executors in the Attempt. A fallback never changes the contract. The acceptance criteria apply to whichever executor produced the result. A gate can also be a Stage whose `fallback` is `human`.

### Verification

Each criterion can declare who verifies it, keyed by criterion id.

```yaml
verification:
  style-consistency: semantic
  plan-approval: human
```

| Source | Meaning |
| --- | --- |
| `deterministic` | A rule, schema, or script decides. Same input, same verdict. |
| `semantic` | A model judges. The verdict can vary and carries a confidence. |
| `human` | A person judges, in a named role. |

- Every key in `verification` is a criterion id in `acceptance`.
- A criterion without an entry has an unspecified source.
- The verification source is independent of the executor.
- Operations records the verdict of each criterion with its source in the Attempt.

### Conditional execution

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

A Stage whose `when` is false is skipped, not failed. A skipped Stage produces no Artifacts, so a consumer that needs its output must not depend on it unconditionally. Combinations (`and`, `or`) and `in` with a list are out of scope, because the restricted definition format has no inline lists.

### Maturity

A Stage matures when evidence supports a more deterministic executor.

```text
exploratory (agent) → codifying → hybrid (logic + fallback) → deterministic (logic)
```

- Maturity changes only through a new Stage version.
- Moving from `executor: agent` to `executor: logic` with `fallback: agent` is a new Stage version.
- When acceptance falls, the Stage returns to the previous step in a new version.
- Attempts are the evidence. An Attempt that always ends in the fallback shows the first executor does not cover the cases.

### Validation rules

For the validator, when the fields are present. Rule 4 is implemented.

1. `executor: agent` requires `model`. *(proposed)*
2. `executor: logic` or `human` does not allow `model`. *(proposed)*
3. `fallback` differs from `executor`, and `human` has no fallback. *(proposed)*
4. `mode: deterministic` requires `executor: logic`. *(implemented)*
5. `executor: logic` requires at least one `executable` or `hybrid` Skill. *(proposed)*

## Open points

- `spec/models.md` previously said the Stage contract does not expose the model. `model` stays a proposal. If adopted, it is execution configuration pinned by Stage version.
- Not in version 1: several resolvers per Stage, ordered resolution, confidence thresholds, a reliability target, observed determinism metrics, and a link to a generated implementation Artifact.
- Schema changes pending for the proposed extensions: `model`, `fallback`, `verification`, and `when` as an object.
- A human `edit` creates a new instance. Whether acceptance reruns on it is decided here as: acceptance reruns.
- Attempt storage, event format, and the three views (by Run, by Stage across Runs, by Artifact) belong to the [observability reference](observability.md).
