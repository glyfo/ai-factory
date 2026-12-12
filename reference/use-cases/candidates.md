# Candidate use cases

Status: candidates, not definitions. Nothing here is validated.

Candidates are documented here and are not in `reference/factories/`, because an incomplete Factory must not be in the validated collection. Each one becomes a use case when its definitions are complete.

| Priority | Factory | Business value | Architectural focus | What it should expose that the existing Factories do not |
| --- | --- | --- | --- | --- |
| 1 | Business | What the company is and can do, stated once for every other Factory. | Handling an incomplete input: unknowns recorded as assumptions, and a human confirmation. | The root of the other Factories. `business-strategy` is the one Artifact that two Factories consume and nothing produces. Defined after the commercial domain model, so that its contracts serve product, service, consulting and staffing companies. |
| 2 | Media | Attention, education and distribution. | Multimodal composition and production cardinality. | One asset per scene, parallel production of clips, a final composition. This is the case that tests per-element production. |
| 3 | Sales | Qualified commercial conversations that turn into proposals. | Production per account and external contact with compliance. | One account plan and one proposal per account, a human approval before any contact, and pricing as a hypothesis. To be decided whether it is a Factory of its own or part of the GTM Factory. |
| 4 | Software | Business capabilities and operational improvement. | Incremental production and dependency preservation. | A product with versioned dependencies, tests as acceptance, and release of increments that must not break what exists. Applies to software companies only. |
| 5 | Research | Evidence and decision support. | Exploration, verification and uncertainty. | Open-ended production with uncertain results, using `exploratory` mode. |
| 6 | Education | Capability development. | Structured composition and delayed outcome evaluation. | Learning outcomes observed long after production. Tests the outcome pattern of WEB-14. |

## GTM

The GTM Factory exists with its initial scope: see [gtm.md](gtm.md). What is not defined yet (the brand, the offers, the commercial model, the commercial assets and the learning from results) is not listed as a candidate until its definitions can be written.

## Why this order

The order follows a generic company. The Business Factory is the root, because every other Factory starts from facts about the company. The GTM Factory is next, and it exists with its initial scope. Media and Sales follow because they extend the path to revenue: assets for the market, then conversations with accounts. Software comes last because it applies only to companies that build software.

Media and Sales expose requirements that the existing Factories do not. Media produces many parts of one result, so it needs the per-element production that the Web Factory could only work around. Sales produces per account and contacts people outside the company, so it needs a human approval and a compliance check before an external effect.

## Not candidates

- **Marketing** is part of the GTM Factory. Its concerns, the brand and the commercial assets, belong to the same production path, and a separate Factory would split them between two owners without a boundary that a verifiable output justifies. It is reconsidered only if the GTM scope shows a distinct output and a distinct owner.
- **Knowledge** is the `knowledge-production` Line of the Web Factory. It becomes a Factory of its own when a second Factory needs it.

Do not add a use case that only repeats a pattern already shown.
