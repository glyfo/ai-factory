# Business Factory research

Status: research record for the [Business Factory](business.md), not normative. It says what was looked up, how far each source was checked, and how it shaped the contracts. It does not claim that the contracts are sufficient for any real company.

## Question

What is the stable base that every other Factory can start from, for any kind of company: product, service, consulting, staffing, software, managed services or AI-native? The research looked for how a business is described in established frameworks and in a structured-data standard, how strategy is separated from the business model, how capabilities differ from offers, and how to handle what is not known.

## Sources and how far each was checked

| Source | Used for | Checked |
| --- | --- | --- |
| [Strategyzer, the Business Model Canvas](https://www.strategyzer.com/the-business-model-canvas-1) | The canvas describes how a business creates, delivers and captures value. It is "a claim, not a plan": it is dated, versioned and redrawn as evidence arrives. The right side is the market, the left side what it takes to serve it, and value propositions sit between them. | Page read |
| [schema.org Organization](https://schema.org/Organization) | The identity facts a structured standard keeps: `legalName`, `foundingDate`, `address`, `areaServed`, `numberOfEmployees`, `knowsAbout`, `makesOffer`, `parentOrganization`, `subOrganization`, `taxID`, `slogan`, `naics`, `isicV4`. It has no property for a business model or a value proposition. | Page read |
| Business Model Generation (Osterwalder and Pigneur, 2010): the nine building blocks | Customer segments, value propositions, channels, customer relationships, revenue streams, key resources, key activities, key partnerships and cost structure. | Search results only. The Strategyzer page does not list the blocks. The book was not read |
| Revenue stream types of the canvas | Asset sale, usage fee, subscription fees, lending, renting or leasing, licensing, brokerage fees and advertising, with fixed and dynamic pricing. | Secondary sources that reproduce the canvas poster |
| Lean Canvas (Maurya) | The business model as hypotheses to test. Adds problem, solution, key metrics and unfair advantage. | Secondary summaries. The original post was not opened |
| Assumptions mapping (Bland and Osterwalder, Testing Business Ideas) | Assumptions are made explicit and ranked by importance and evidence, under the lenses desirability, feasibility and viability. A fourth lens, adaptability, appears in the Strategyzer version. | Search results from Strategyzer and Mural pages, which are promotional |
| OMG Business Motivation Model | Ends (what the business wants to be or achieve) and means (how), directives that constrain the means, and influencers that change them. | Secondary sources and the OMG issue tracker. The specification and its current version were not read |
| Rumelt, Good Strategy Bad Strategy | The kernel of a strategy: a diagnosis, a guiding policy and coherent actions. | Secondary summaries. The book was not read |
| Business capability modeling (BIZBOK, TOGAF) | Capabilities are defined in business terms, there is one capability map for a business, and an automated capability is still a business capability. | The TOGAF page requires a sign-in and could not be read. BIZBOK was checked only through its glossary and third-party summaries |
| Maister, Managing the Professional Service Firm | For professional services, the economics depend on rate, utilization, leverage and margin. | Secondary summaries |

No source was found for staffing or managed-service business models. They are treated by design in the contracts, not by evidence.

## What the research supports

1. **A business is described by a fixed set of elements, and that set is not in the structured-data standard.** The canvas gives the elements. schema.org has identity facts and offers but no model, so the model needs a domain contract.
2. **The model and the strategy are different things.** The model says how value is created, delivered and captured. The strategy says what the business wants (ends) and the policy and actions it chose (means), with the constraints it accepts. The earlier `business-strategy` contract mixed the two, because it held the target market and the differentiation next to the objectives.
3. **A capability is not an offer.** A capability is an ability of the business in business terms. An offer is what it sells. The earlier `capability-profile` held offerings next to capabilities.
4. **What is not known must be explicit.** The canvas is a claim to test, and assumptions are ranked by importance and evidence under named lenses. A definition that fills its gaps hides the part that matters most.
5. **A definition is revised as evidence arrives.** The canvas is dated, versioned and redrawn. That is a revision path, not a one-time description.

## How it shaped the Business Factory

| Finding | Decision |
| --- | --- |
| The nine elements describe a business | The Artifact `business-model` has the nine elements as required fields. |
| Services, consulting and staffing are not covered by the product-oriented revenue types, and no source covers staffing or managed services | `business-model` also requires `unit_of_value` and `delivery_model`, in free text, so that a product, a service or a team placed with a client can be said. This is a design decision and is not a finding. |
| Strategy is ends and means | `business-strategy` 2.0.0 has `objectives`, `diagnosis`, `guiding_policy`, `coherent_actions` and `constraints`. `target_market` and `differentiation` leave it: customer segments and value propositions are in the model, and the differentiation is the positioning that the GTM Factory produces. |
| A capability is not an offer | `capability-profile` 2.0.0 drops `offerings`. |
| Assumptions are classified and ranked | `assumption-register` has the lens, the importance and the evidence of each assumption, and the open questions. |
| The definition is revised as evidence arrives | A second Line, `company-revision`, starts from the accepted definition and new evidence. |
| Identity facts follow the standard | The `company` field of the strategy holds identity facts, with the properties of schema.org as a guide. |
| The model is a claim until the owner confirms | The only way to issue a definition is a recorded decision of the owner. |

## What this does not establish

- No real company was studied. The contracts follow frameworks, and whether they serve a given company is untested.
- The contracts declare the fields of each entry, for example that every segment carries a source and a status, but nothing in this repository checks an instance against them. That belongs to Operations.
- The sources marked as secondary may paraphrase the originals inexactly.
- Nothing here measures the effect of a confirmed definition on any outcome.
