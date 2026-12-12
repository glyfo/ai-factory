# Candidate use cases

Status: candidates, not definitions. Nothing here is validated.

Candidates are documented here and are not in `reference/factories/`, because an incomplete Factory must not be in the validated collection. Each one becomes a use case when its definitions are complete.

| Priority | Factory | Business value | Architectural focus | What it should expose that Web does not |
| --- | --- | --- | --- | --- |
| 1 | GTM | Market entry of an early-stage company: coherent brand, offer and channels, and learning. | Per-element production, producing the inputs of another Factory, and compliance gates. | The first Factory upstream of another (it supplies the Web Factory's company inputs). |
| 2 | Media | Attention, education and distribution. | Multimodal composition and production cardinality. | One asset per scene, parallel production of clips, a final composition. This is the case that tests per-element production. |
| 3 | Software | Business capabilities and operational improvement. | Incremental production and dependency preservation. | A product with versioned dependencies, tests as acceptance, and release of increments that must not break what exists. |
| 4 | Knowledge | Accessible and reliable knowledge. | Provenance, freshness and persistent collections. | A collection as the product. Overlaps with `knowledge-production` and should reuse its Artifacts if their meaning is equal. |
| 5 | Research | Evidence and decision support. | Exploration, verification and uncertainty. | Open-ended production with uncertain results, using `exploratory` mode. |
| 6 | Education | Capability development. | Structured composition and delayed outcome evaluation. | Learning outcomes observed long after production. Tests the outcome pattern of WEB-14. |
| 7 | Marketing | Market development. | Cross-Factory composition and outcome feedback. | Overlaps GTM. Decide after GTM whether it is a separate Factory. It would be a test of cross-Factory exchange. |

## GTM

GTM looks representable with the current specification, and more demanding than Media on per-element production because offers, segments, campaigns and emails are all collections. It also reverses the direction the Marketing candidate assumed: the Web Factory consumes company inputs (`business-strategy`, `brand-profile`, `capability-profile`) that no Line produces today, and GTM would produce them. Two decisions are open before formalizing: where the `market-intelligence` and `positioning-definition` Lines live, and how to change the brand contract the Web Factory consumes. Nothing has been formalized. The [stage 0 analysis](gtm-stage-0.md) records the baseline, the status of the earlier evaluation and both decisions.

## Why Media and Software next

After GTM, Media and Software expose requirements the Web Factory does not. The Web Factory is one persistent product that changes by composite changes. Media produces many parts of one result, so it needs the per-element production that Web could only work around. Software evolves in increments that depend on each other and must be checked against what already exists. Together they test whether the two confirmed gaps are real needs or artifacts of one domain.

Do not add a use case that only repeats a pattern already shown. Knowledge, Research, Education and Marketing wait until a Factory exposes something the first three do not.
