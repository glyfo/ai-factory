# Use case 02: GTM Factory

Status: reference use case, initial scope. The definitions are in `reference/factories/gtm/`. The documentation follows the [use case standard](README.md). This document is not normative. The specification is [spec/specification.md](../../spec/specification.md).

This use case is an application of the architecture to one domain. It does not define universal rules, and it does not set the size of AI Factory. It is an example Factory and not the go-to-market of any particular company.

## GTM Factory metrics

These numbers describe the GTM Factory only. They are generated from the definitions by `conformance/report_validation.py` and a test keeps them equal.

<!-- generated:usecase-gtm -->
| Metric | Value |
| --- | --- |
| Lines | 3 |
| Stages | 7 |
| Skills | 4 |
| Artifacts | 11 |
| Human gates | 2 |
| Production scenarios | 9 |
| Scenarios classed representable | 8 |
| Scenarios classed runtime-integration | 1 |
| Scenarios classed outcome-evaluation | 0 |
<!-- /generated:usecase-gtm -->

The scope is deliberately small. The Factory has the Lines that decide how a business is positioned and how its brand is defined. The rest of a go-to-market (the offers, the commercial model, the commercial assets and the learning from results) is not defined yet and is not part of this use case until it is.

| Statement | Means | Section |
| --- | --- | --- |
| Intended business value | What the Factory is designed to change. It has not been observed. | 2 |
| Documented operational requirement | What Operations must do. No implementation exists in this repository. | 7 |
| Specified | The definitions and scenarios exist and validate. | 5, 6, 9 |
| Observed outcome | A business result seen in the market. None has been observed. | 8 |

## 1. Business context

Before a business builds a presence, a brand or a campaign, it has to decide who it serves and why it is different, and that decision has to rest on what the market shows. Without it every later asset repeats a guess.

The stakeholders are the business owner, who approves the position, the people who hold market observations, and every other Factory that starts from the approved position. The need is a market position grounded in evidence, with its unknowns stated, that other Factories can take as an input.

## 2. Business value

This is the intended value. None of it has been observed.

| Dimension | Business objective | Lines that contribute |
| --- | --- | --- |
| Market intelligence | Learn from market observations and find where the business can matter. | `market-intelligence` |
| Positioning | Establish a differentiated market position. | `positioning-definition` |
| Brand | Establish an approved brand strategy and identity that follow from the position. | `brand-development` |

The value is not the report or the statement. It is that later production starts from a decision that was reasoned and approved.

## 3. Produced assets

| Asset | Artifact | Identity and lifecycle | Business objective |
| --- | --- | --- | --- |
| Market view | `market-opportunity-report` | A new version when the signals change. Lists its assumptions and unknowns. | Market intelligence |
| Market position | `positioning-statement` | Versioned and approved. Replaced when the strategy or the market view changes. | Positioning |
| Brand strategy | `brand-platform` | Versioned and approved. Replaced when the position changes. Purpose and values are decided by the owner. | Brand |
| Brand identity | `brand-profile` | Versioned and approved together with the platform. | Brand |

The business strategy (`business-strategy`), the business model (`business-model`) and the observations (`market-signal`) come from outside the Factory. The [Business Factory](business.md) produces the strategy and the model. This Factory never invents any of them.

## 4. Complete product lifecycle

```text
Observe the market           (outside the Factory) market-signal
Understand the market        market-intelligence
Find opportunities           market-intelligence
Propose a position           positioning-definition
Approve the position         positioning-definition
Define the brand platform    brand-development
Design the identity          brand-development
Approve the brand            brand-development
Hand the position over       Operations supplies it to other Factories
Revisit                      when the signals or the strategy change
Retire                       a position is replaced by a new version
```

An approved position is not edited. A change is a new position that goes through the same approval. Other Factories take the approved `positioning-statement` as an input, and the Web Factory is the first one that does.

## 5. Factory composition

Three Lines, each with its own production objective, input and output contracts and acceptance criteria.

| Line | Stages | Receives | Delivers |
| --- | --- | --- | --- |
| `market-intelligence` | 2 | `business-strategy`, `market-signal` | `market-opportunity-report` |
| `positioning-definition` | 2 | `business-strategy`, `business-model`, `market-opportunity-report` | `positioning-statement` |
| `brand-development` | 3 | `positioning-statement`, `business-model`, `business-strategy` | `brand-platform`, `brand-profile` |

Why they are separate Lines. A refresh of the market view must not force a new position (GTM-03), and a position can change without a new analysis (GTM-02). The brand follows the position and is approved on its own, because a business can hold a position and not yet have a brand (GTM-07). Each has an output that is useful on its own.

Decisions behind this scope:

| Decision | Choice | Reason |
| --- | --- | --- |
| Where market intelligence and positioning live | Here, and not in the Web Factory. | They are go-to-market decisions made before a presence exists. The dependency goes one way: this Factory produces the position and the Web Factory consumes it. |
| How to evolve the brand contract | An upstream `brand-platform` Artifact, with `brand-profile` unchanged. | Existing consumers keep their contract. The platform is defined together with the Line that produces it, because an Artifact that no Stage uses is rejected. The Line gives `brand-profile` a producer, and this Factory becomes its owner. |
| Contract of the platform | One Artifact with strategy and expression (purpose, audience, insight, competitive frame, positioning, differentiator, benefits, proof, values, personality, voice principles, essence and a brief for the identity). | The frameworks that were read agree on these elements, see [brand-research.md](brand-research.md). Splitting strategy from expression was not needed to gate the approval, which is one human decision. |

## 6. Production contracts

The graph of the Lines, inferred from the Artifacts, is in [gtm/graph.md](gtm/graph.md). The Stages are in `reference/factories/gtm/stages/`.

| Stage | Mode | Executor | What it produces |
| --- | --- | --- | --- |
| `market.analyze` | adaptive | | Findings, each tied to the signals that support it. |
| `opportunity.identify` | adaptive | | Opportunities with their impact, confidence, assumptions and unknowns. |
| `positioning.define` | adaptive | | A proposed position with the proof each differentiator needs. |
| `positioning.approve` | guided | human | The approved position, with the approving role recorded. |
| `brand.platform.define` | adaptive | | A proposed brand platform, with purpose and values as proposals and the unknowns listed. |
| `brand.identity.design` | adaptive | | A proposed identity, each choice tied to an element of the platform. |
| `brand.approve` | guided | human | The approved platform and profile, with the approving role recorded. |

Design rules this Factory follows:

- **Unknowns are recorded, not filled.** The report states its assumptions and unknowns, and the position lists the proof it still needs.
- **The decision is human.** The position becomes a statement only through a recorded decision of a business role.
- **Reuse only where the meaning is equal.** `market.research` is a Skill of the foundation group and is also used by the Web Factory. `positioning.definition` is in the group of this Factory.

## 7. Operational continuity

This section states documented requirements for Factory Operations. They are not implemented capabilities: no implementation exists in this repository.

Each Run is finite. A position is replaced by a new Run, never changed in place.

| Trigger | Production need | Line the Operations layer activates |
| --- | --- | --- |
| New market signals | Refresh the market view. | `market-intelligence` |
| A change of strategy or of the market view | Revisit the position. | `positioning-definition` |
| A rejected approval | Revise the proposal. | `positioning-definition` or `brand-development` |
| An approved new position | Revisit the brand. | `brand-development` |

Responsibilities that belong to Operations and not to the definition: supplying the accepted `positioning-statement` as the input of a Run of another Factory, deciding when a published presence rests on a position that is no longer current (GTM-06), and refusing a stale input.

## 8. Business and production evaluation

The three kinds of evaluation are defined in the [Business Output Model](../../spec/business-output.md#three-kinds-of-evaluation). In this Factory:

| Evaluation | Where it appears |
| --- | --- |
| Technical acceptance | The acceptance criteria of the Stages, for example that every finding cites its signals. |
| Business acceptance | `positioning.approve`, which records the decision and the approving role. |
| Business outcome | Not produced here. Whether the position served the business is seen in later results that this Factory does not observe. |

## 9. Production scenarios

Nine scenarios, each in `reference/use-cases/gtm/scenarios/`.

| ID | Scenario | Lines | Validation |
| --- | --- | --- | --- |
| [GTM-01](gtm/scenarios/GTM-01.yaml) | Establish a market position from observed signals | `market-intelligence`, `positioning-definition` | representable |
| [GTM-02](gtm/scenarios/GTM-02.yaml) | Update the business position | `positioning-definition` | representable |
| [GTM-03](gtm/scenarios/GTM-03.yaml) | Refresh the market view without changing the position | `market-intelligence` | representable |
| [GTM-04](gtm/scenarios/GTM-04.yaml) | Reject a position that the evidence does not support | `market-intelligence`, `positioning-definition` | representable |
| [GTM-05](gtm/scenarios/GTM-05.yaml) | Hand the approved position to another Factory | `positioning-definition`, `presence-development` | representable |
| [GTM-06](gtm/scenarios/GTM-06.yaml) | Detect that a published presence rests on an old position | `positioning-definition`, `presence-evolution` | runtime-integration |
| [GTM-07](gtm/scenarios/GTM-07.yaml) | Develop the brand from the approved position | `brand-development` | representable |
| [GTM-08](gtm/scenarios/GTM-08.yaml) | Reject a brand platform that proposes beliefs the owner does not hold | `brand-development` | representable |
| [GTM-09](gtm/scenarios/GTM-09.yaml) | Hand the approved brand to another Factory | `brand-development`, `presence-development` | representable |

**Representable** means the definitions contain the Lines, Artifacts and criteria the scenario needs, and its Artifacts can flow between its Lines. A test checks that, by identifier. It does not mean a Run was executed. In GTM-05 and GTM-09 the flow crosses from this Factory to the Web Factory, and only the Artifact identifier is checked: nothing verifies that the two contracts mean the same, and nothing connects the two Runs. GTM-06 needs an engine and is not validated.

GTM-04 is the case that is rejected, GTM-06 the one that fails, and GTM-03 the one that ends without any further production.

## 10. Validation status

Status for each of the five validation levels, defined in [the validation levels](../../conformance/validation-levels.md).

| Level | Status for the GTM Factory |
| --- | --- |
| Specification conformance | The GTM Factory adds no rule. The universal rules are tested on the fixture. |
| Factory conformance | Validated. The Factory passes the same validator as the fixture, and its graphs equal `gtm/graph.md`. |
| Scenario representability | Validated for the scenarios classed `representable`, by identifier. No Run was executed. |
| Runtime integration | Not executed. GTM-06 needs an engine. |
| Business outcome evaluation | Not executed. No outcome has been observed. |

## 11. Architectural findings

Supported by the existing specification, without extension:

- Ownership by domain: the Lines that decide the position are in the Factory that is about the go-to-market, and the Web Factory takes the result as an input.
- A Line that takes an Artifact produced by a Line of another Factory, followed by identifier.
- A human decision as the only way to turn a proposal into a statement.

Limits that this use case shows:

- Nothing in the definitions says which Factory produces a Line input. A Line input is valid whether or not any Factory produces it.
- Staleness across Factories cannot be expressed in a definition. It belongs to Operations.
- This scope has no collection: one report and one statement per Run. Per-element production is not exercised here, and it will matter when offers, segments or campaigns are added.

Not defined yet: the offers, the commercial model, the commercial assets and the learning from results.

The brand contract rests on a bounded research of brand frameworks, see [brand-research.md](brand-research.md). Most of it was checked in secondary sources only, and the purpose and the values of a brand are beliefs of the business, so the Line proposes them and the owner decides.
