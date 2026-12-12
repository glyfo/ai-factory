# Evaluation: a Go-to-Market Factory

Status: evaluation of a candidate use case, written before any definition exists. It creates no Factory, Skill or Artifact, validates nothing and is not normative. Counts marked "estimate" are design estimates, not measurements. Statements about the repository are checked against it.

## The question

Can AI Factory take an incipient description of a company and produce its branding, its products, its website and its email campaigns, and assemble them into a go-to-market (GTM) model? And what would building it show about the architecture?

## Answer in short

- **Yes, it is representable with the current specification.** Every part has a counterpart already shown by the Web Factory: assumptions behave like unsupported claims, approvals are human gates, launching is a publication.
- **It is the right next use case, and more demanding than Media or Software for two reasons.** It forces per-element production (N offers, N segments, N campaigns, N emails), which the specification defers ([GAP-002](gap-register.md#gap-002)), and it is the first use case that produces the inputs of another Factory ([GAP-011](gap-register.md#gap-011)).
- **It should be one Factory next to the Web Factory, not a bigger Web Factory and not five Factories.** Two decisions need an owner before formalization (see Decisions).
- **It must be phased.** The complete scope is about as large as the Web Factory (ten Lines against nine), and open-ended. A first phase of four new Lines already tests the open gaps.

## What the repository already shows

The Web Factory has 13 Line inputs that no Line produces. Three of them describe the company, and a GTM Factory would be their producer.

| Input | Consumed today by | Contract fields |
| --- | --- | --- |
| `business-strategy` | `market-intelligence`, `positioning-definition`, `knowledge-production`, `demand-development`, `presence-assessment` | company, objectives, target_market, differentiation, maturity |
| `brand-profile` | `presence-development`, `presence-evolution`, `knowledge-production`, `evidence-production` | colors, typography, tone |
| `capability-profile` | `presence-development` | capabilities, offerings, facts, owner, effective_date |

Two Web Lines are really GTM concerns: `market-intelligence` and `positioning-definition`. They sit in the Web Factory because the Web use case was the only one. The GTM Factory would need both, upstream of the website. This is a boundary finding, not a defect, and it is decision D1 below.

The Web candidate list expected a Marketing Factory that consumes Web Artifacts. The evaluation points the other way: GTM is upstream of the Web, and the website is one of its channels.

## Business output

| Concept | For a GTM Factory |
| --- | --- |
| Business purpose | Let an early-stage company reach its first buyers with a coherent offer, a recognizable brand and channels it can run, and learn which of its assumptions hold. |
| Value dimensions | Clarity (who, what, why), coherence (brand, offer and channels say the same thing), reach (access to qualified buyers), demand (qualified conversations), learning (hypotheses tested). |
| Deliverables | A brand profile, an offer for each product, a GTM model, a campaign package ready to launch, and the website through the Web Factory. |
| Business acceptance | A business role approves the brand, each offer, the GTM model and each campaign, and a compliance role approves what is sent. |
| Observed outcomes | Replies, qualified conversations and pipeline. They arrive after production, and no Artifact declares them achieved. |

The central rule carries over from the Web Factory: **an incipient definition has unknowns, and unknowns are recorded as assumptions, never filled in.** A price, a market size or a customer claim that the facts do not support is an assumption or a hypothesis. This is the same discipline as claims in the Web Factory ([business-output.md](../spec/business-output.md)).

## Proposed structure

One Factory, `gtm`, with these Lines. Names are provisional.

| Line | Objective | Receives | Delivers | Phase |
| --- | --- | --- | --- | --- |
| `company-definition` | Turn an incomplete description into a confirmed company profile and a list of what is not known. | `company-brief` | `business-strategy`, `capability-profile`, `assumption-register` | 1 |
| `market-intelligence` | Find the opportunities the market offers. | `business-strategy`, `market-signal` | `market-opportunity-report` | 1, see D1 |
| `positioning-definition` | Approve a market position. | `business-strategy`, `market-opportunity-report` | `positioning-statement` | 1, see D1 |
| `brand-development` | Define the brand platform and identity from the position. | `positioning-statement`, `business-strategy` | `brand-profile` | 1 |
| `offer-definition` | Define one product offer: problem, value, packaging, pricing hypothesis. | `capability-profile`, `positioning-statement`, `market-opportunity-report` | `offer` | 1 |
| `gtm-model-definition` | Assemble segments, value propositions, channels, motion and the hypotheses to test. | `positioning-statement`, `brand-profile`, `offer-portfolio`, `market-opportunity-report` | `gtm-model`, `hypothesis-register` | 1 |
| `campaign-production` | Produce an email sequence for one segment and offer, with a compliance decision. | `gtm-model`, `brand-profile`, `offer`, `audience-segment` | `campaign-package` | 2 |
| `campaign-launch` | Approve and send a campaign, and verify what was sent. | `campaign-package`, `launch-target` | `launch-record` | 2 |
| `gtm-learning` | Compare observed results with the hypotheses and propose revisions. | `gtm-baseline`, `campaign-observation`, `hypothesis-register` | `gtm-evaluation`, `revision-proposals` | 3 |
| `gtm-model-evolution` | Revise the model from approved proposals. | `gtm-baseline`, `revision-proposals` | `gtm-model` | 3 |

The website is not rebuilt here. After phase 1 the Web Factory takes `brand-profile`, `positioning-statement` and `capability-profile` as Line inputs, exactly as it does today, and its Lines run as they are.

Estimate: ten Lines, about 40 Stages, about 30 new Artifact contracts and about 8 new Skills (brand strategy, offer design, segmentation, channel selection, GTM modeling, email sequencing, consent and compliance review, experiment design). The Web Factory's `claim-register`, `business-approval`, `claim.verification`, `copy.writing` and `brand.composition` should be reused because their meaning is equal. The existing `outcome-observation` is tied to a web release and should not be reused for campaigns.

## Fit with the specification

| Requirement | Fit | How |
| --- | --- | --- |
| Incipient input, unknowns recorded | Supported | A domain contract, `assumption-register`, and an acceptance criterion that no assumption is stated as fact. Same pattern as the claim register. |
| Human approvals (owner, brand, leadership, compliance) | Supported | Human gates. The roles stay in prose, which adds evidence to [GAP-008](gap-register.md#gap-008). |
| Brand, offer and GTM model as persistent products | Supported, pattern repeats | The baseline and release pattern of [GAP-004](gap-register.md#gap-004) reappears for `gtm-model`. Two uses justify documenting it as a standard pattern. |
| Several products, segments, campaigns and emails | Needs a workaround | Composite Artifacts (`offer-portfolio`, `email-sequence`) or one Run per element. [GAP-002](gap-register.md#gap-002) applies here more strongly than in the Web Factory. |
| A campaign whose inputs vary by segment and channel | Needs a workaround | Composite input assembled by Operations. [GAP-001](gap-register.md#gap-001) again. |
| Producing the inputs of another Factory | Supported, untested | Artifact ids are global, so the Web Lines already take `brand-profile`. The validator cannot say which inputs come from another Factory ([GAP-011](gap-register.md#gap-011)). |
| Sending email | Representable, not executable | `campaign-launch` is deterministic with a recorded restore or stop reference. Execution is runtime ([GAP-013](gap-register.md#gap-013)). |
| Consent and compliance | Representable | A compliance gate and an approval Artifact. Enforcement and jurisdiction rules are runtime and domain content. |
| Learning from results | Representable, not executable | Same as WEB-14: observations arrive after production. Business outcome evaluation is not executed here. |

Nothing in the list needs a new entity, field or schema. Two items need a workaround that the register already records, and that is the value of the use case.

## Hypotheses to test when formalizing

These are predictions, not findings. None is a gap until a definition shows it.

| # | Hypothesis | How it would be confirmed |
| --- | --- | --- |
| H1 | Per-element production is needed in at least three places (offers, campaigns, emails), so GAP-002 is a real requirement and not a Media artifact. | The composite Artifacts hide acceptance that should apply per element. |
| H2 | A change to a shared contract such as `brand-profile` affects Factories that the definition cannot list, so cross-Factory impact needs a conformance report. | The report of consumers by Artifact is needed to change a contract safely. |
| H3 | When the brand or position changes, the website and the campaigns become stale, and the definition has no way to say so. | A scenario that pivots the position needs Operations to decide which Runs to start. This is an Operations requirement, not a definition rule. |
| H4 | The baseline and release pattern is general. | `gtm-model` needs it without a new construct. |
| H5 | Role names for gates (owner, brand lead, compliance) are needed in the definition to route work. | Three or more gates cannot be told apart by prose. |

## Decisions needed before formalizing

| # | Decision | Options | Recommendation |
| --- | --- | --- | --- |
| D1 | Where do `market-intelligence` and `positioning-definition` live? | Keep in `web` and let `gtm` consume them. Move to `gtm` and let `web` consume them. | Move. They are GTM decisions, and the website should depend on them and not the other way. It is a major version of the Web Factory: its outputs, scenarios WEB-01 and WEB-02 (the only ones that list those Lines), and the graph document change, and the tests will name each one. |
| D2 | One Factory, several, or an extension of the Web Factory? | A single large Factory. One Factory per area (brand, offer, email, web). `gtm` next to `web`. | `gtm` next to `web`. The website has its own persistent lifecycle. Separate brand, offer and email Factories would share most Artifacts and add coordination for no separate ownership or cadence. |
| D3 | How to change `brand-profile`, which the Web Factory consumes? | Extend the contract. Add an upstream `brand-platform` and keep `brand-profile` as the applied identity. | Add `brand-platform` upstream. Adding a field to `brand-profile` is a contract change for every consumer. |
| D4 | How much to formalize first? | The full scope. Four Lines. | Phase 1, the four new Lines plus the moved ones, with scenarios. That is enough to test GAP-001, GAP-002 and GAP-011 and to feed the 0.8.0 decision. |
| D5 | Pricing, sales motion and non-email channels | In scope as definitions. Only as hypotheses. | Hypotheses and a human decision. Selling is outside the definition, and a price is never produced without support. |

## Phases

1. **Phase 1.** `company-definition`, `brand-development`, `offer-definition`, `gtm-model-definition`, plus decision D1. Scenarios for an incipient brief, missing information, a first brand, a first offer, an additional offer, and handing the outputs to the Web Factory.
2. **Phase 2.** `campaign-production` and `campaign-launch`, with scenarios for a segment campaign, a compliance rejection, a launch and a failed send (runtime).
3. **Phase 3.** `gtm-learning` and `gtm-model-evolution`, with a pivot scenario that exercises H3.

Each phase follows the [use case standard](../reference/use-cases/README.md) and the playbook in [CONTRIBUTING.md](../CONTRIBUTING.md#add-a-use-case). Nothing is added to `reference/factories/` until a phase is complete.

## What it would add to the evidence for 0.8.0

| Gap | Effect |
| --- | --- |
| [GAP-001](gap-register.md#gap-001), [GAP-002](gap-register.md#gap-002) | A second, independent use case. This is what the [proposal](proposal-0.8.0.md) waits for before changing the definition. |
| [GAP-008](gap-register.md#gap-008) | More gates with distinct roles. |
| [GAP-011](gap-register.md#gap-011) | The first real cross-Factory exchange. |
| [GAP-013](gap-register.md#gap-013) | A second kind of external effect. |
| New | H2 and H3 as candidate gaps, if confirmed. |

## Risks

- **Scope.** A go-to-market is open-ended. The phases and D5 limit it. Without them the Factory grows without a finish line.
- **Invented market content.** The input is incomplete, so a model will be tempted to fill it. The assumption register and its acceptance criteria are the control, and a reviewer must reject unsupported claims.
- **Compliance varies by jurisdiction.** The definition states the gate and the criteria in neutral terms. Rules by country are domain content and runtime.
- **Moving two Lines.** D1 changes a published Factory. It needs a major version and a migration note.

## Recommendation

Proceed with phase 1 after deciding D1 and D3. It is the use case that most advances the 0.8.0 decision, because it is independent of the Web Factory in its demands, and it turns the Web Factory's external inputs into a real exchange between Factories.
