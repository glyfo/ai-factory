# Use case 03: Business Factory

Status: reference use case. The definitions are in `reference/factories/business/`. The documentation follows the [use case standard](README.md), and the research behind its contracts is in [business-research.md](business-research.md). This document is not normative. The specification is [spec/specification.md](../../spec/specification.md).

This use case is an application of the architecture to one domain. It does not define universal rules, and it does not set the size of AI Factory. It is an example Factory and not the definition of any particular company.

## Business Factory metrics

These numbers describe the Business Factory only. They are generated from the definitions by `conformance/report_validation.py` and a test keeps them equal.

<!-- generated:usecase-business -->
| Metric | Value |
| --- | --- |
| Lines | 2 |
| Stages | 4 |
| Skills | 5 |
| Artifacts | 9 |
| Human gates | 1 |
| Production scenarios | 7 |
| Scenarios classed representable | 6 |
| Scenarios classed runtime-integration | 1 |
| Scenarios classed outcome-evaluation | 0 |
<!-- /generated:usecase-business -->

The Factory is the root of the others. It states what a company is and what it can do, so that the GTM and Web Factories, and the ones that will follow, start from confirmed facts and not from guesses.

| Statement | Means | Section |
| --- | --- | --- |
| Intended business value | What the Factory is designed to change. It has not been observed. | 2 |
| Documented operational requirement | What Operations must do. No implementation exists in this repository. | 7 |
| Specified | The definitions and scenarios exist and validate. | 5, 6, 9 |
| Observed outcome | A business result seen in the market. None has been observed. | 8 |

## 1. Business context

Every Factory needs to know what the company is and what it can do. A company at the start, or one that never wrote it down, has an incomplete description that often lives in the owner's head. If each Factory fills the gaps on its own, each invents a different company.

The stakeholders are the owner, who knows the business and decides what is confirmed, the people who hold facts about it, and every Factory that starts from the definition. The need is one confirmed definition, with its gaps stated, that others take as an input and that is revised as evidence arrives.

## 2. Business value

This is the intended value. None of it has been observed.

| Dimension | Business objective | Lines that contribute |
| --- | --- | --- |
| Clarity | State what the company is, whom it serves, how it creates value and what it can do. | `company-definition` |
| Honesty about what is unknown | Keep every unsupported statement visible as an assumption or an open question. | `company-definition`, `company-revision` |
| A definition that stays current | Revise the definition when new facts or evidence arrive, and keep what they do not change. | `company-revision` |

The value is not the documents. It is that every later production starts from the same confirmed facts and knows which parts are still assumed.

## 3. Produced assets

| Asset | Artifact | Identity and lifecycle | Business objective |
| --- | --- | --- | --- |
| How the company creates, delivers and captures value | `business-model` | Versioned. Replaced by a new confirmation. Has the nine elements of the model, the unit of value and the delivery model. | Clarity |
| What the company can do | `capability-profile` | Versioned. Capabilities in business terms, apart from offers. | Clarity |
| Its objectives and its choices | `business-strategy` | Versioned. Objectives, diagnosis, guiding policy, coherent actions, constraints. | Clarity |
| What is not known | `assumption-register` | Produced with each definition. Assumptions by lens and importance, and the open questions. | Honesty about what is unknown |
| The owner's decision | `company-confirmation` | One per definition, with the answers to the open questions. | Honesty about what is unknown |

The owner's description (`company-brief`) and new evidence (`company-evidence`) come from outside the Factory. The Factory never invents them. The Business Factory owns `business-strategy` and `capability-profile`, which the GTM and Web Factories consume.

## 4. Complete product lifecycle

```text
The owner describes the company     (outside the Factory) company-brief
Structure the description           company-definition
Identify what is not known          company-definition
The owner decides                   company-definition
Issue the definition                company-definition
Other Factories start from it       Operations supplies it as an input
New evidence arrives                (outside the Factory) company-evidence
Revise                              company-revision
Retire                              a definition is replaced by a new confirmation
```

A confirmed definition is not edited. A change is a revision that goes through the same decision. The model is treated as a claim, as the framework it follows prescribes, and not as a plan.

## 5. Factory composition

Two Lines, each with its own objective, contracts and acceptance.

| Line | Stages | Receives | Delivers |
| --- | --- | --- | --- |
| `company-definition` | 3 | `company-brief` | `business-model`, `capability-profile`, `business-strategy`, `assumption-register`, `company-confirmation` |
| `company-revision` | 3 | `company-baseline`, `company-evidence` | `business-model`, `capability-profile`, `business-strategy`, `assumption-register`, `company-confirmation` |

Why two Lines. The first starts from the owner's description, and the second from an accepted definition and new evidence. A revision needs the accepted definition as a starting point, and that is a different Artifact from what a revision issues. The two share the Stages that identify assumptions and record the decision.

Decisions behind this scope:

| Decision | Choice | Reason |
| --- | --- | --- |
| Boundary with the GTM Factory | This Factory states what the company is and can do. The GTM Factory decides how it goes to market: position, brand, offers, channels. | The facts do not depend on the market entry, and every other Factory needs them. |
| `business-strategy` | Version 2.0.0 keeps ends and means, and drops `target_market` and `differentiation`. | Customer segments and value propositions are elements of the business model, and the differentiation is the positioning of the GTM Factory. |
| `capability-profile` | Version 2.0.0 drops `offerings`. | A capability is an ability. What the company sells is an offer. |
| The GTM Factory | `positioning.define` also takes the `business-model`. | The position is how the value propositions are presented to the customer segments. |

The research behind these choices, and what it did not establish, is in [business-research.md](business-research.md).

## 6. Production contracts

The graph of both Lines is in [business/graph.md](business/graph.md). The Stages are in `reference/factories/business/stages/`.

| Stage | Mode | Executor | What it produces |
| --- | --- | --- | --- |
| `brief.structure` | adaptive | | A draft of the model, the capabilities and the strategy, with the source of each statement and each unknown marked. |
| `revision.draft` | adaptive | | A draft that applies new evidence to the accepted definition and keeps what the evidence does not touch. |
| `assumptions.identify` | guided | | The assumptions, by lens, importance and evidence, and the open questions. |
| `company.confirm` | guided | human | The owner's decision, and the confirmed model, capabilities and strategy. |

Design rules this Factory follows:

- **Unknowns are recorded, not filled.** A statement without a source is an assumption or an open question. It is never written as a fact.
- **Only the owner confirms.** The definition is issued through a recorded decision of the confirming role, and what the owner did not confirm stays marked as an assumption.
- **No kind of company is assumed.** The unit of value and the delivery model are explicit, so that a service or a team placed with a client is described as well as a product.
- **Reuse only where the meaning is equal.** `claim.verification` is shared with the Web Factory. `business.modeling`, `assumption.mapping`, `capability.mapping` and `strategy.articulation` are Skills of the foundation group.

## 7. Operational continuity

This section states documented requirements for Factory Operations. They are not implemented capabilities: no implementation exists in this repository.

| Trigger | Production need | Line the Operations layer activates |
| --- | --- | --- |
| A company wants to be defined | Produce the first confirmed definition. | `company-definition` |
| New facts or new evidence | Revise the definition. | `company-revision` |
| Facts expire, or another Factory finds a contradiction | Revise the definition. | `company-revision` |

Responsibilities that belong to Operations and not to the definition: materializing `company-baseline` from the latest confirmed definition, supplying the issued Artifacts as inputs of Runs of other Factories, and noticing that a definition is out of date (BUSINESS-07).

## 8. Business and production evaluation

The three kinds of evaluation are defined in the [Business Output Model](../../spec/business-output.md#three-kinds-of-evaluation). In this Factory:

| Evaluation | Where it appears |
| --- | --- |
| Technical acceptance | The acceptance criteria of the Stages, for example that every statement cites its source. |
| Business acceptance | `company.confirm`, which records the decision and the confirming role. |
| Business outcome | Not produced here. Whether the definition described the company accurately shows in later production and is not observed by this Factory. |

## 9. Production scenarios

Seven scenarios, each in `reference/use-cases/business/scenarios/`.

| ID | Scenario | Lines | Validation |
| --- | --- | --- | --- |
| [BUSINESS-01](business/scenarios/BUSINESS-01.yaml) | Define a company from an incomplete brief | `company-definition` | representable |
| [BUSINESS-02](business/scenarios/BUSINESS-02.yaml) | Record what is unknown instead of filling it | `company-definition` | representable |
| [BUSINESS-03](business/scenarios/BUSINESS-03.yaml) | Describe a service company without assuming a product | `company-definition` | representable |
| [BUSINESS-04](business/scenarios/BUSINESS-04.yaml) | Do not issue what the owner does not confirm | `company-definition` | representable |
| [BUSINESS-05](business/scenarios/BUSINESS-05.yaml) | Revise the definition when new evidence arrives | `company-revision` | representable |
| [BUSINESS-06](business/scenarios/BUSINESS-06.yaml) | Hand the confirmed definition to the GTM Factory | `company-definition`, `positioning-definition` | representable |
| [BUSINESS-07](business/scenarios/BUSINESS-07.yaml) | Detect that a definition is out of date | `company-revision` | runtime-integration |

**Representable** means the definitions contain the Lines, Artifacts and criteria the scenario needs, and its Artifacts can flow between its Lines. A test checks that, by identifier. It does not mean a Run was executed. BUSINESS-03 shows that the contracts do not assume a product, but it checks only that the criteria exist: whether a draft really describes a service well is judged by the criteria at run time. BUSINESS-06 crosses to the GTM Factory and checks identifiers only. BUSINESS-07 needs an engine and is not validated.

BUSINESS-04 is the case that is rejected, BUSINESS-07 the one that fails, and BUSINESS-02 the one that ends with unknowns still open.

## 10. Validation status

Status for each of the five validation levels, defined in [the validation levels](../../conformance/validation-levels.md).

| Level | Status for the Business Factory |
| --- | --- |
| Specification conformance | The Business Factory adds no rule. The universal rules are tested on the fixture. |
| Factory conformance | Validated. The Factory passes the same validator as the fixture, alone and with the others, and its graphs equal `business/graph.md`. |
| Scenario representability | Validated for the scenarios classed `representable`, by identifier. No Run was executed. |
| Runtime integration | Not executed. BUSINESS-07 needs an engine. |
| Business outcome evaluation | Not executed. No outcome has been observed. |

## 11. Architectural findings

Supported by the existing specification, without extension:

- A root Factory whose outputs other Factories take as inputs, with a single owner for each contract.
- The same Stages in two Lines, one that starts from a description and one that starts from an accepted definition.
- The baseline pattern for a persistent definition, with the accepted definition as a different Artifact from what a revision issues.
- A human decision as the only way to turn a draft into a definition.

Limits that this use case shows:

- The contracts of this Factory declare the fields of each entry (`entry_fields`), for example that every statement has a source and a status. A test checks that the declaration is consistent. Whether an instance follows it is checked by Operations, and this repository holds no instance.
- A company with several business units, markets or models would need one definition for each. This Factory produces one definition per Run, and per-element production is not exercised.
- The research behind the contracts used frameworks and a standard, not real companies. It found no source for staffing or managed-service models, so the unit of value and the delivery model are a design decision.
- Expiry and out-of-date detection belong to Operations.
