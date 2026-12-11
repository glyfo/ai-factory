# Proposal for 0.8.0

Status: proposal. It is built only from the [gap register](gap-register.md). Nothing here is implemented in 0.7.5.

## Principle

0.8.0 changes the core only where a use case shows that the existing mechanisms are insufficient. A change needs two independent use cases, or one use case plus a cost that the workaround cannot avoid.

## Confirmed requirements

| Priority | Gap | Evidence | Options | Recommendation |
| --- | --- | --- | --- | --- |
| 1 | [GAP-001](gap-register.md#gap-001) Optional or heterogeneous inputs | Eight of the 22 Web scenarios rely on the composite `change-material`. | An optional marker on an input. An input that accepts one of several declared types. Keep the composite. | Decide after the Software use case. If it needs the same, adopt the smaller of the first two options. |
| 2 | [GAP-002](gap-register.md#gap-002) Collections and per-element production | WEB-11 and WEB-22 become composite changes. | The cardinality draft in the specification (section 7). | Test it on the Media use case first. It is the case built for it. |

## Operations contract additions

These do not change the definition format. They belong in `docs/operations.md`.

| Gap | Addition |
| --- | --- |
| [GAP-003](gap-register.md#gap-003) | How Operations materializes a Run input from one item of an Artifact. |
| [GAP-006](gap-register.md#gap-006) | A current release and a refusal rule for a stale baseline. |
| [GAP-010](gap-register.md#gap-010) | Triggers and activation, with the Web trigger table as the example. |
| [GAP-013](gap-register.md#gap-013) | The restore step after a failed publication. |
| [GAP-014](gap-register.md#gap-014) | Scenario fixtures a runtime can execute. |

## Candidates that need a second use case

| Gap | Question | Risk of deciding now |
| --- | --- | --- |
| [GAP-007](gap-register.md#gap-007) | Should acceptance criteria carry a category (technical, business, outcome)? Compare with the proposed `verification`. | The Web split into separate Artifacts may be enough. |
| [GAP-008](gap-register.md#gap-008) | Should a human gate name a role as a field? | Roles may not need routing in the definition. |
| [GAP-011](gap-register.md#gap-011) | Should the validator report which Line inputs no Line delivers? | May be noise in a single Factory. Meaningful across Factories. |

## Not proposed

- Conditional execution (`when`). [GAP-005](gap-register.md#gap-005) is solved without it.
- An event or schedule language ([GAP-015](gap-register.md#gap-015), rejected).
- A new entity for assets, products or releases. They are Artifacts.

## Method before the 0.8.0 freeze

1. Formalize the Media use case, with per-scene production, against the cardinality draft.
2. Formalize the Software use case, which needs incremental production and dependency preservation.
3. Re-evaluate GAP-001, GAP-002, GAP-007, GAP-008 and GAP-011 with three use cases.
4. Freeze 0.8.0 with only the gaps that are still confirmed.
