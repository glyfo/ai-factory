# Use case standard

A use case is a complete Factory in `factories/<id>/` plus one document in `docs/use-cases/`. It proves that the specification can represent a real production system, and it is the evidence for changing the specification. A use case adds no entity, field or rule. It passes the same validator as every other definition.

## Design principle

A Factory is defined by the business value it produces, not by the technology it uses. The design sequence is a principle, not an execution model.

```text
Business value → production objectives → Factory → Lines → Stages → Skills → Artifacts → implementation
```

Every Factory states a clear relationship between its production objectives, the Artifacts it produces and the value expected. Technology is an implementation choice and appears in no definition.

## What a use case contains

| Part | Location |
| --- | --- |
| Factory, Lines, Stages | `factories/<id>/` |
| Skills it references | `skills/` |
| Artifact contracts it references | `artifacts/` |
| Use case document | `docs/use-cases/<id>.md` |
| Production graphs | `docs/use-cases/<id>/graph.md`, equal to the `--graph` output |
| Scenarios | `docs/use-cases/<id>/scenarios/<ID>.yaml`, one per scenario |
| Scenario tests | `tests/use_cases/` |
| Gaps found | `docs/architecture/gap-register.md` |

A Factory never depends on an undefined reference. An incomplete Factory is not added to `factories/`. It stays a candidate in [candidates.md](candidates.md).

## Document structure

Every use case document has these ten sections, in this order.

1. **Business context.** The problem, the stakeholders, the market and the organizational need.
2. **Business value.** What the Factory is meant to change for the business, apart from its technical outputs.
3. **Produced assets.** The assets produced, maintained or evolved, their identity, lifecycle and relationship to objectives.
4. **Complete product lifecycle.** From first production through operation, maintenance, evolution, evaluation and retirement, where they apply.
5. **Factory composition.** Every Line, its objective, and why it exists on its own.
6. **Production contracts.** Stages, Skills, input and output Artifacts and acceptance criteria.
7. **Operational continuity.** How independent Runs serve one product: triggers, dependencies, external observations and responsibilities.
8. **Business and production evaluation.** Technical acceptance, business acceptance and observed outcomes, kept apart.
9. **Production scenarios.** Successful, unsuccessful, exceptional and no-change cases.
10. **Architectural findings.** What the specification supports, what needs clarification and what cannot be represented.

## Scenarios

A scenario is a YAML file in the repository subset. It has an `id`, a `title`, a `validation` class, an `expected` result, and lists of `lines`, `input_artifacts`, `materialized_artifacts`, `output_artifacts`, `acceptance`, `operations`, `rules` and `gaps`. An acceptance entry is `<stage>.<criterion>`. A materialized Artifact is one that Operations resolves, such as a baseline.

| Class | Meaning | Counted as validated |
| --- | --- | --- |
| `representable` | The definitions contain what the scenario needs and its Artifacts flow between its Lines. Checked statically. | Representability only. |
| `runtime-integration` | Needs execution and external effects. | No. |
| `outcome-evaluation` | Needs observed business results. | No. |

Never report an unexecuted scenario as a passed test.

## Validation levels

| Level | Purpose | Where |
| --- | --- | --- |
| Specification conformance | Universal rules, independent of any real use case. | `tests/test_definitions.py`, `tests/fixtures/example/` |
| Factory conformance | Every complete Factory passes the same validator. | `tests/test_factories.py` |
| Scenario validation | Scenarios are representable. | `tests/use_cases/` |
| Runtime integration | Real execution and external effects. | Outside this repository |
| Outcome evaluation | Observed business results. | Outside this repository |

A Factory definition is not invalid because a runtime does not implement it yet. Representability and runtime readiness are different questions.

## Gaps and decisions

A limitation found while formalizing a use case goes to the [gap register](../architecture/gap-register.md) with its evidence. A candidate is not a confirmed limitation. Before a core change is proposed, the alternatives are tried in this order: the existing specification, domain Artifact contracts, Line and Stage composition, Operations, a documentation clarification, and the runtime. A core extension is proposed only when they are all demonstrably insufficient, and the smallest change wins. Rejected alternatives and their reasons are recorded in [decisions.md](../architecture/decisions.md).

## Reuse

Reuse a Skill or an Artifact contract only when its meaning is equal. Do not share a definition because the names look alike. Keep a domain contract explicit when its validation or acceptance differs.
