# Candidate use cases

Status: candidates, not definitions. Nothing here is validated.

Candidates are documented here and are not in `reference/factories/`, because an incomplete Factory must not be in the validated collection. Each one becomes a use case when its definitions are complete.

| Priority | Factory | Business value | Architectural focus | What it should expose that Web does not |
| --- | --- | --- | --- | --- |
| 1 | Media | Attention, education and distribution. | Multimodal composition and production cardinality. | One asset per scene, parallel production of clips, a final composition. This is the case that tests per-element production. |
| 2 | Software | Business capabilities and operational improvement. | Incremental production and dependency preservation. | A product with versioned dependencies, tests as acceptance, and release of increments that must not break what exists. |
| 3 | Knowledge | Accessible and reliable knowledge. | Provenance, freshness and persistent collections. | A collection as the product. Overlaps with `knowledge-production` and should reuse its Artifacts if their meaning is equal. |
| 4 | Research | Evidence and decision support. | Exploration, verification and uncertainty. | Open-ended production with uncertain results, using `exploratory` mode. |
| 5 | Education | Capability development. | Structured composition and delayed outcome evaluation. | Learning outcomes observed long after production. Tests the outcome pattern of WEB-14. |
| 6 | Marketing | Market development. | Cross-Factory composition and outcome feedback. | Overlaps the GTM Factory. Decide when the GTM scope grows whether it is a separate Factory. It would be a test of cross-Factory exchange. |

## GTM

The GTM Factory exists with its initial scope: see [gtm.md](gtm.md). What is not defined yet (the brand, the offers, the commercial model, the commercial assets and the learning from results) is not listed as a candidate until its definitions can be written.

## Why Media and Software next

Media and Software expose requirements the Web Factory does not. The Web Factory is one persistent product that changes by composite changes. Media produces many parts of one result, so it needs the per-element production that Web could only work around. Software evolves in increments that depend on each other and must be checked against what already exists. Together they test whether the two confirmed gaps are real needs or artifacts of one domain.

Do not add a use case that only repeats a pattern already shown. Knowledge, Research, Education and Marketing wait until a Factory exposes something the first three do not.
