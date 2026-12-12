# Use case 01: Web Factory

Status: reference use case, the first complete one. The definitions are in `reference/factories/web/`. The documentation follows the [use case standard](README.md). This document is not normative. The specification is [spec/specification.md](../../spec/specification.md), and the findings below feed the [gap register](../../evolution/gap-register.md).

This use case is an application of the architecture to one domain. It does not define universal rules, and it does not set the size of AI Factory.

## Web Factory metrics

These numbers describe the Web Factory only. They are generated from the definitions by `conformance/report_validation.py` and a test keeps them equal. The metrics of the architecture are reported separately in the [validation report](../../evolution/validation-report.md).

<!-- generated:usecase-web -->
| Metric | Value |
| --- | --- |
| Lines | 9 |
| Stages | 42 |
| Skills | 15 |
| Artifacts | 50 |
| Human gates | 8 |
| Production scenarios | 22 |
| Scenarios classed representable | 19 |
| Scenarios classed runtime-integration | 2 |
| Scenarios classed outcome-evaluation | 1 |
<!-- /generated:usecase-web -->

How to read this document:

| Statement | Means | Section |
| --- | --- | --- |
| Intended business value | What the Factory is designed to change. It has not been observed. | 2 |
| Documented operational requirement | What Operations must do for this use case. No implementation exists in this repository. | 7 |
| Specified | The definitions and scenarios exist and validate. | 5, 6, 9 |
| Observed outcome | A business result seen in the market. None has been observed. | 8 |


## 1. Business context

A company needs customers, partners and AI systems to find it, understand it and trust it. Its website is where that happens. Most companies treat the site as a project: it is built, launched and then drifts away from the business. Capabilities change, evidence accumulates and goes unpublished, content ages, and the site stops describing the company.

The stakeholders are the business owner, who sets objectives and approves positioning, the people who run customer projects and own the facts, an editor, and the customers and agents who read the result. The need is a digital presence that stays true to the business and grows in value over time.

## 2. Business value

This is the intended value. None of it has been observed.

The Factory produces a business asset, not a technology product. Its value is the contribution of the presence to seven dimensions.

| Dimension | Business objective | Lines that contribute |
| --- | --- | --- |
| Positioning | Establish a differentiated market position. | `positioning-definition`, `presence-development`, `presence-evolution` |
| Visibility | Increase discovery by customers and AI systems. | `presence-development`, `presence-assessment`, `knowledge-production` |
| Authority | Demonstrate relevant and specialized knowledge. | `knowledge-production`, `presence-assessment` |
| Trust | Reduce perceived risk through verified evidence. | `evidence-production`, `presence-development` |
| Demand | Develop interest in business capabilities. | `demand-development`, `presence-evolution` |
| Engagement | Enable meaningful customer interactions. | `presence-development`, `presence-evolution` |
| Market intelligence | Learn from market behavior and feedback. | `market-intelligence`, `presence-assessment` |

Technical outputs such as a built site or a published page are means. The value is what they change for the business, and that is observed later, not produced.

## 3. Produced assets

| Asset | Artifact | Identity and lifecycle | Business objective |
| --- | --- | --- | --- |
| Market position | `positioning-statement` | Versioned and approved. Replaced when the strategy changes. | Positioning |
| Digital presence | `presence-release` | One per publication, each naming the release it replaced. | Visibility, engagement |
| Pages and structure | `presence-build`, `release-candidate` | Every page has a stable identity and a version. | Visibility, engagement |
| Knowledge | `knowledge-asset` | Stable identity, version, review date. Refreshed, consolidated or retired. | Authority, visibility |
| Evidence | `evidence-asset` | Stable identity, traceable to records, with an authorization expiry. | Trust |
| Claims | `claim-register` | One entry per claim with its support status. | Trust |
| Demand plans | `demand-development-plan` | Approved with indicators and an observation period. | Demand |
| Assessments | `presence-assessment-report`, `authority-gap-report`, `agentic-readiness-report`, `outcome-evaluation`, `improvement-proposals` | Evidence for decisions. | All |

The strategic digital assets the Factory supports, and where each one is produced.

| Strategic digital asset | Artifact | Line |
| --- | --- | --- |
| Corporate identity and positioning | `positioning-statement`, `brand-profile` | `positioning-definition` |
| Product and service representations | `presence-plan`, `presence-content` | `presence-development`, `presence-evolution` |
| Solution and industry pages | `presence-plan`, `presence-content` | `presence-development`, `presence-evolution` |
| Blog and editorial content | `knowledge-asset` | `knowledge-production` |
| Research and specialized knowledge | `research-dossier`, `knowledge-asset` | `knowledge-production` |
| Case studies and customer success stories | `evidence-asset` | `evidence-production` |
| Verified testimonials and business outcomes | `evidence-asset` | `evidence-production` |
| Methodologies and capability demonstrations | `knowledge-asset` for a methodology, `evidence-asset` for a demonstration | `knowledge-production`, `evidence-production` |
| Landing pages and commercial experiences | `presence-plan` interactions, `demand-development-plan` | `presence-development`, `demand-development`, `presence-evolution` |
| Documentation and structured business information | `presence-content` structured data | `presence-development`, `presence-evolution` |
| Human and authorized agent interaction | `presence-plan` interactions, `agentic-readiness-report` | `presence-development`, `presence-assessment` |

A presence without a plan for knowledge, evidence, authority and discoverability is not strategically complete, and `presence.plan` records each missing piece as an evidence gap or a discoverability plan. Missing evidence is a business gap and is never filled with a claim the facts do not support.

The facts of the business (`business-strategy`, `capability-profile`, `business-activity-record`, `evidence-authorization`) and the observations (`market-signal`, `outcome-observation`) come from outside the Factory. The Factory never invents them.

## 4. Complete product lifecycle

```text
Understand the market        market-intelligence
Establish positioning        positioning-definition
Build digital presence       presence-development, presence-publication
Demonstrate capabilities     evidence-production, presence-evolution
Publish knowledge            knowledge-production, presence-evolution
Develop authority            distributed (see below)
Attract demand               demand-development
Enable engagement            presence-development, presence-evolution
Observe business outcomes    presence-assessment
Identify opportunities       presence-assessment, market-intelligence
Improve existing assets      presence-evolution, presence-publication
Repeat
```

Operational integrity, security, accessibility, freshness, recovery, migration and retirement are covered as follows.

| Concern | Where |
| --- | --- |
| Integrity, security posture, accessibility, performance | `presence.test`, `change.test`, `release.verify`, `presence.assess` |
| Freshness | `presence.assess.freshness-checked`, `knowledge.verify.freshness-set`, review dates in assets |
| Recovery | `presence-publication` with an earlier release candidate, and the rollback reference in `publication-record` |
| Migration and retirement | `change.apply.retirement-safe` and a change plan of kind retire or migrate |

**Authority** is an externally observed outcome. No Line produces it. It is approached by four production objectives: knowledge, evidence, accurate claims and discoverability. `presence-assessment` measures the distance and `authority.gaps.identify` lists the gaps, and the report never declares authority achieved. See the decision in [decisions.md](../../evolution/decisions.md).

## 5. Factory composition

Nine Lines. Each has its own production objective, its own input and output contracts and its own acceptance criteria.

| Line | Stages | Receives | Delivers |
| --- | --- | --- | --- |
| `demand-development` | 3 | `market-opportunity-report`, `business-strategy`, `outcome-evaluation` | `demand-development-plan` |
| `evidence-production` | 6 | `business-activity-record`, `evidence-authorization`, `brand-profile` | `evidence-asset` |
| `knowledge-production` | 6 | `knowledge-opportunity`, `knowledge-inventory`, `business-strategy`, `brand-profile` | `knowledge-asset` |
| `market-intelligence` | 2 | `business-strategy`, `market-signal` | `market-opportunity-report` |
| `positioning-definition` | 2 | `business-strategy`, `market-opportunity-report` | `positioning-statement` |
| `presence-assessment` | 5 | `presence-baseline`, `business-strategy`, `outcome-observation` | `presence-assessment-report`, `agentic-readiness-report`, `outcome-evaluation`, `authority-gap-report`, `improvement-proposals` |
| `presence-development` | 8 | `positioning-statement`, `capability-profile`, `brand-profile` | `release-candidate`, `claim-register` |
| `presence-evolution` | 6 | `change-request`, `change-material`, `presence-baseline`, `brand-profile` | `release-candidate`, `claim-register` |
| `presence-publication` | 4 | `release-candidate`, `publication-target` | `presence-release` |

The six candidate Lines of the brief were evaluated against the specification. The result is nine, not six.

| Candidate | Decision | Reason |
| --- | --- | --- |
| `market-intelligence` | Kept. | Independent objective and a reusable output. |
| `presence-development` | Kept, narrowed to the initial production. | Positioning and publication moved out. |
| `knowledge-production` | Kept. | A knowledge asset has its own identity and lifecycle. |
| `evidence-production` | Kept. | Evidence needs authorization and verification that content does not. |
| `demand-development` | Kept. | Produces a plan, which Operations turns into change requests. |
| `presence-evolution` | Kept. | Changes the published asset from a baseline. |
| Audit and integrity | Added as `presence-assessment`. | A Stage always runs, so a no-change result (WEB-13) needs a Line that can end with an empty proposal list and cause no change Run. |
| Positioning | Added as `positioning-definition`. | Positioning changes without the presence changing (WEB-02), and in the other direction. |
| Publication | Added as `presence-publication`. | Publishing must be repeatable without rebuilding (WEB-18, WEB-19) and must be the only step that touches the outside. |
| Authority development | Not a Line. | It is an outcome. See the section above. |

## 6. Production contracts

The full graph of every Line is in [web/graph.md](web/graph.md), inferred from the Artifacts. Each Stage has its objective, input and output Artifacts, execution mode, Skills and acceptance criteria in `reference/factories/web/stages/`.

Design rules the Factory follows.

- **Claims are first class.** Every factual statement links to a claim with a support status. A claim without support is omitted or listed as a gap, never written as fact (WEB-06). Missing evidence is a business gap and not a reason to write something stronger than the facts.
- **Technical and business acceptance are different Artifacts.** `technical-report` records measured checks. `business-approval` records a decision by a business role. They are produced by different Stages.
- **Eight human gates.** `positioning.approve`, `presence.review`, `knowledge.approve`, `evidence.authorize`, `evidence.review`, `demand.review`, `change.review` and `release.approve`. Each acceptance sentence names the decision and the role.
- **Deterministic steps are explicit.** `presence.build`, `candidate.assemble`, `knowledge.package`, `evidence.package`, `release.publish`, `release.record` and `change.candidate.assemble` use `executor: logic`.
- **Knowledge.** research, plan, write, verify, approve, package. Acceptance covers source fidelity, original contribution, audience relevance, business alignment, editorial quality, traceability and freshness. Publication frequency is not an acceptance criterion.
- **Evidence.** extract, verify, authorize, compose, review, package. Acceptance covers factual accuracy, metric integrity, customer authorization, confidentiality, traceability and expiry.
- **Agentic presence.** Planned in `presence.plan` and assessed in `agentic.assess` along three dimensions: discoverability, understandability and actionability. Structured data, APIs and agent protocols are implementation choices and appear in no definition.

Skills are reused only where the semantics are equal: `brand.composition`, `claim.verification`, `copy.writing`, `quality.assessment`, `change.analysis`, `outcome.analysis` and `market.research` are shared across Lines. `information.architecture`, `semantic.markup`, `positioning.definition`, `web.auditing` and `release.management` are specific to web.

## 7. Operational continuity

This section states documented requirements for Factory Operations. They are not implemented capabilities: no implementation exists in this repository.

One website evolves through many Runs. Each Run is finite. Nothing runs indefinitely.

```text
Run: positioning-definition       → positioning-statement
Run: presence-development         → release-candidate
Run: presence-publication         → presence-release 1
Run: presence-assessment          → improvement-proposals
Run: knowledge-production         → knowledge-asset
Run: presence-evolution           → release-candidate  (starts from presence-release 1)
Run: presence-publication         → presence-release 2
```

The identity of the site is the chain of releases. A `presence-release` names every asset with its identity and version and the release it replaced. A later Run starts from a `presence-baseline`, which Operations materializes from the latest accepted release. The two Artifacts are different contracts. The release records what was published. The baseline is the starting point of a change and adds the inventory and the captured time. The Factory respects the rule of the specification on receiving and producing an Artifact type, without renaming.

| Trigger | Production need | Line the Operations layer activates |
| --- | --- | --- |
| New business capability | Update digital representation. | `presence-evolution` |
| Completed customer project | Produce verified evidence. | `evidence-production` |
| Knowledge opportunity | Produce editorial content. | `knowledge-production` |
| Market signal | Evaluate positioning or demand. | `market-intelligence` |
| Content expiration | Refresh or retire assets. | `presence-assessment`, then `knowledge-production` or `presence-evolution` |
| Technical issue | Restore operational integrity. | `presence-assessment`, `presence-publication` |
| Scheduled assessment | Evaluate existing value. | `presence-assessment` |
| Authorized business request | Evolve the presence. | `presence-evolution` |

The triggers describe operational needs. No definition mentions events or schedules ([GAP-010](../../evolution/gap-register.md#gap-010), [GAP-015](../../evolution/gap-register.md#gap-015)).

Responsibilities that belong to Operations and not to the definition: choosing which Line to activate, materializing `presence-baseline`, `change-material`, `knowledge-opportunity` and `knowledge-inventory`, refusing a stale publication, restoring a release after a failure, and collecting `outcome-observation`.

## 8. Business and production evaluation

The three kinds of evaluation are defined in the [Business Output Model](../../spec/business-output.md#three-kinds-of-evaluation). In the Web Factory they are produced as follows.

| Evaluation | Artifacts |
| --- | --- |
| Technical acceptance | `technical-report`, `publication-verification` |
| Business acceptance | `business-approval`, `editorial-approval`, `evidence-approval`, `release-approval` |
| Business outcome | `outcome-observation`, `outcome-evaluation` |

Observations arrive after the Run that produced the asset has ended and enter a later Run as an Artifact that refers to the release (WEB-14). `outcomes.evaluate` must state confounding factors and must not present correlation as proof.

| Dimension | Indicators |
| --- | --- |
| Positioning | Relevance and consistency of market representation. |
| Visibility | Organic discovery, impressions, qualified traffic. |
| Authority | Relevant external references and observed recognition. |
| Trust | Verified evidence coverage and customer confidence signals. |
| Demand | Qualified interest and commercial opportunities. |
| Engagement | Meaningful customer interactions. |
| Market intelligence | Actionable findings from market observations. |
| Integrity | Availability, security, accuracy and freshness. |

Indicators are read against objectives. Publication volume, raw traffic or technical performance alone are not measures of business value.

## 9. Production scenarios

Twenty-two scenarios, each in `reference/use-cases/web/scenarios/` with its Lines, Artifacts, acceptance criteria, operational dependencies, applicable rules and gaps.

| ID | Scenario | Lines | Validation | Gaps |
| --- | --- | --- | --- | --- |
| [WEB-01](web/scenarios/WEB-01.yaml) | Establish initial digital presence | `market-intelligence`, `positioning-definition`, `presence-development`, `presence-publication` | representable | GAP-004 |
| [WEB-02](web/scenarios/WEB-02.yaml) | Update business positioning | `positioning-definition`, `presence-evolution`, `presence-publication` | representable | GAP-001, GAP-004 |
| [WEB-03](web/scenarios/WEB-03.yaml) | Introduce a new product or service | `presence-evolution`, `presence-publication` | representable | GAP-001 |
| [WEB-04](web/scenarios/WEB-04.yaml) | Produce and publish a knowledge asset | `knowledge-production`, `presence-evolution`, `presence-publication` | representable | GAP-001, GAP-003 |
| [WEB-05](web/scenarios/WEB-05.yaml) | Produce a verified case study | `evidence-production`, `presence-evolution`, `presence-publication` | representable | GAP-001 |
| [WEB-06](web/scenarios/WEB-06.yaml) | Reject unsupported business claims | `evidence-production`, `presence-development` | representable | none |
| [WEB-07](web/scenarios/WEB-07.yaml) | Identify a knowledge or evidence gap | `presence-assessment` | representable | GAP-003 |
| [WEB-08](web/scenarios/WEB-08.yaml) | Discover an organic visibility opportunity | `presence-assessment` | representable | GAP-003 |
| [WEB-09](web/scenarios/WEB-09.yaml) | Improve a commercial interaction | `demand-development`, `presence-evolution`, `presence-publication` | representable | GAP-001, GAP-003 |
| [WEB-10](web/scenarios/WEB-10.yaml) | Refresh outdated content | `presence-assessment`, `knowledge-production`, `presence-evolution`, `presence-publication` | representable | GAP-001, GAP-003, GAP-004 |
| [WEB-11](web/scenarios/WEB-11.yaml) | Consolidate overlapping content | `presence-assessment`, `knowledge-production`, `presence-evolution`, `presence-publication` | representable | GAP-001, GAP-002 |
| [WEB-12](web/scenarios/WEB-12.yaml) | Retire obsolete content or capabilities | `presence-evolution`, `presence-publication` | representable | GAP-001, GAP-012 |
| [WEB-13](web/scenarios/WEB-13.yaml) | Complete an assessment without actionable changes | `presence-assessment` | representable | GAP-005 |
| [WEB-14](web/scenarios/WEB-14.yaml) | Evaluate delayed business outcomes | `presence-assessment`, `demand-development` | outcome-evaluation | GAP-009 |
| [WEB-15](web/scenarios/WEB-15.yaml) | Preserve unaffected assets during incremental changes | `presence-evolution` | representable | GAP-004 |
| [WEB-16](web/scenarios/WEB-16.yaml) | Handle concurrent production requests | `presence-evolution`, `presence-publication` | runtime-integration | GAP-006 |
| [WEB-17](web/scenarios/WEB-17.yaml) | Reject an invalid production candidate | `presence-evolution` | representable | none |
| [WEB-18](web/scenarios/WEB-18.yaml) | Handle publication failure | `presence-publication` | runtime-integration | GAP-013 |
| [WEB-19](web/scenarios/WEB-19.yaml) | Recover a previously accepted release | `presence-publication` | representable | GAP-004 |
| [WEB-20](web/scenarios/WEB-20.yaml) | Maintain traceability across multiple Runs | `presence-development`, `presence-publication`, `presence-evolution`, `presence-publication` | representable | GAP-004 |
| [WEB-21](web/scenarios/WEB-21.yaml) | Evaluate agentic discoverability and authorized interaction | `presence-assessment`, `presence-evolution`, `presence-publication` | representable | GAP-008 |
| [WEB-22](web/scenarios/WEB-22.yaml) | Migrate or retire the complete digital presence | `presence-evolution`, `presence-publication` | representable | GAP-002, GAP-012 |

**Representable** means the definitions contain the Lines, Artifacts and criteria the scenario needs, and its Artifacts can flow between its Lines. A test checks exactly that. It does not mean a Run was executed. **runtime-integration** and **outcome-evaluation** scenarios need execution or real observations and are not counted as validated. See the [validation report](../../evolution/validation-report.md).

Successful, unsuccessful, exceptional and no-change cases are covered: WEB-01 to 05 and 09 succeed, WEB-06, 17 and 18 reject or fail, WEB-16 and 19 are exceptional, and WEB-13 is the no-change case.

## 10. Validation status

Status for each of the five validation levels, defined in [the specification](../../spec/specification.md#validation-levels). The counts are in the [validation report](../../evolution/validation-report.md).

| Level | Status for the Web Factory |
| --- | --- |
| Specification conformance | The Web Factory adds no rule. The universal rules are tested on the fixture. |
| Factory conformance | Validated. The Factory passes the same validator as the fixture, and its graphs equal `web/graph.md`. |
| Scenario representability | Validated for the scenarios classed `representable`, and only as representability. No Run was executed. |
| Runtime integration | Not executed. WEB-16 and WEB-18 need a runtime. |
| Business outcome evaluation | Not executed. WEB-14 needs observations. No outcome has been observed. |

## 11. Architectural findings

Supported by the existing specification, without extension:

- Finite Runs over one persistent product, through a release chain and an Operations-materialized baseline.
- Cross-Line exchange of Artifacts, including a plan from one Line becoming a request in another.
- Human gates with decisions recorded, and deterministic Stages beside them.
- Technical, business and outcome evaluation as separate Artifacts.
- No-change results, through a separate assessment Line.
- Reuse of Skills across Lines.

Needs clarification, now documented:

- The baseline and release pattern ([GAP-004](../../evolution/gap-register.md#gap-004)).
- No-change completion ([GAP-005](../../evolution/gap-register.md#gap-005)).

Cannot be represented without a workaround, and recorded as confirmed gaps:

- Optional or heterogeneous inputs per Run ([GAP-001](../../evolution/gap-register.md#gap-001)). The workaround is the composite `change-material`.
- Collections and per-element production ([GAP-002](../../evolution/gap-register.md#gap-002)).

Candidates that one use case does not prove: acceptance categories ([GAP-007](../../evolution/gap-register.md#gap-007)), roles of human gates ([GAP-008](../../evolution/gap-register.md#gap-008)) and the provider of a Line input ([GAP-011](../../evolution/gap-register.md#gap-011)).

The full register is in [gap-register.md](../../evolution/gap-register.md). The proposal for 0.8.0 is in [proposal-0.8.0.md](../../evolution/proposal-0.8.0.md).
