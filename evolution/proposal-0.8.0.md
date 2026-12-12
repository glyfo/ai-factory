# Proposal for 0.8.0

Status: proposal, organized by the architectural scope each item affects. It is built only from the [gap register](gap-register.md) and reflects the three models in [models.md](../spec/models.md#architectural-models). Nothing here is implemented in 0.7.6.

## Principle

0.8.0 changes a model only where a use case shows that the existing mechanisms are insufficient. A change needs two independent use cases, or one use case plus a cost that the workaround cannot avoid. A domain-specific requirement is solved in the domain, not in the core.

## Factory Definition

| Priority | Gap | Evidence | Options | Recommendation |
| --- | --- | --- | --- | --- |
| 1 | [GAP-001](gap-register.md#gap-001) Optional or heterogeneous inputs. Confirmed. | The Web Factory relies on the composite `change-material` in eight scenarios. | An optional marker on an input. An input that accepts one of several declared types. Keep the composite. | Decide after the Software use case. If it needs the same, adopt the smaller of the first two options. |
| 2 | [GAP-002](gap-register.md#gap-002) Collections and per-element production. Confirmed. | WEB-11 and WEB-22 become composite changes. | The cardinality draft in the specification (section 7). | Test it on the Media use case first, which is built for it. |
| 3 | [GAP-008](gap-register.md#gap-008) Human gate roles. Candidate. | Eight gates name a role only in prose. | A role field, or keep prose. | Needs a second use case. |

## Factory Operations

These do not change the definition format. They belong in `spec/operations.md`, and an implementation realizes them.

| Gap | Addition to the Operations contract |
| --- | --- |
| [GAP-003](gap-register.md#gap-003) | How a Run input is materialized from one item of an Artifact. |
| [GAP-006](gap-register.md#gap-006) | A current release and a refusal rule for a stale baseline. |
| [GAP-010](gap-register.md#gap-010) | Triggers and activation, with the Web trigger table as the example. |

[GAP-015](gap-register.md#gap-015) is rejected: no event or schedule language enters the definition.

## Factory Business Output

| Gap | Question | Risk of deciding now |
| --- | --- | --- |
| [GAP-007](gap-register.md#gap-007) Acceptance categories. Candidate. | Should acceptance carry a category (technical, business, outcome)? Compare with the proposed `verification` in the Stage contract. | The Web split into separate Artifacts may be enough. |

[GAP-004](gap-register.md#gap-004) and [GAP-009](gap-register.md#gap-009) are resolved with domain contracts and the existing Line input mechanism. No change is proposed.

## Conformance Framework

| Gap | Proposal |
| --- | --- |
| [GAP-011](gap-register.md#gap-011) Provider of a Line input. Candidate. | Report which Line inputs no Line delivers. May be noise in one Factory and meaningful across Factories. Decide with the Marketing candidate. |
| [GAP-014](gap-register.md#gap-014) Scenarios that need execution. | Provide scenario fixtures that a runtime can execute. |
| [GAP-016](gap-register.md#gap-016) Operations requirements have no conformance suite. Candidate. | An engine conformance suite in `conformance/`, made of Run fixtures and expected Operations records, one or more per OPS requirement, that an external engine runs and reports against. Core still contains no engine. |

GAP-017 is not proposed for 0.8.0. It reopens ADR-014 before 1.0.0, and only after a first engine runs the suite of GAP-016.

## Runtime Implementation

[GAP-013](gap-register.md#gap-013) publication failure: specify the restore step in the Operations contract and leave the mechanism to an implementation.

## Reference Use Case

[GAP-012](gap-register.md#gap-012) is a Web domain requirement that its Artifact contracts already solve. No core change.

## Not proposed

- Conditional execution (`when`). [GAP-005](gap-register.md#gap-005) is solved without it.
- A new entity or field for assets, products, releases or business value. They are Artifacts, and business value is documented.
- A new schema for metrics or for the gap register.

## Method before the 0.8.0 freeze

The [GTM evaluation](evaluation-gtm-factory.md) offers a second route to the evidence for the first two items, because GTM needs per-element production and produces the inputs of another Factory. The order below can start with GTM instead of Media.

1. Formalize the Media use case, with per-scene production, against the cardinality draft.
2. Formalize the Software use case, which needs incremental production and dependency preservation.
3. Re-evaluate the confirmed and candidate gaps with three use cases.
4. Freeze 0.8.0 with only the gaps that are still confirmed.
