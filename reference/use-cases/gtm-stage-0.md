# GTM candidate: stage 0 analysis

Status: analysis of a candidate use case, for review. It defines no Factory, Skill or Artifact, it is not normative, and it changes nothing in Core, in the Web Factory or in any shared contract. The industry research that the full brief asks for has not been done, so every statement about the GTM industry here is a hypothesis.

## 1. Scope

GTM is meant as an example Factory, a use case that shows Core applied to a business domain, in the same way as the [Web Factory](web.md). It is not the implementation of one company's go-to-market. For that reason:

- A plan for a particular company (its portfolio, prices, staffing offer or market entry) is out of scope. A neutral reference scenario replaces it.
- The model must stay industry-agnostic: product, service, consulting, staffing, software and managed-service companies are all valid inputs.

This stage covers the baseline, the requirements that apply, the status of the earlier GTM evaluation, and the two open decisions. The industry research, the domain model, the Factory proposal, the economics and the roadmap are later stages.

## 2. Baseline

| Item | Value |
| --- | --- |
| Release | `v0.7.11`, commit `bf85f85`, the tip of `main` when this was run |
| Command | `python3 conformance/check.py` |
| Specification conformance | 33 tests, passed |
| Factory conformance | 12 tests, passed |
| Scenario representability | 11 tests, passed |
| Runtime integration | not executed |
| Business outcome evaluation | not executed |

The result shows that the existing definitions conform to the validation rules. It does not show that any Factory runs, that an engine meets the Operations requirements, or that any commercial outcome occurs. `reference/factories/` holds one Factory, `web`. There is no Media Factory.

## 3. Requirements that apply

| Applies to | Requirements of the [specification](../../spec/specification.md) |
| --- | --- |
| A GTM factory definition | DEF-001 to DEF-005, DEF-010 to DEF-016, DEF-020 to DEF-022, DEF-030, DEF-031, DEF-040 to DEF-042, DEF-050, and the validation rules VAL-001 to VAL-010 and VAL-013 to VAL-016 |
| Its business meaning | BIZ-001 and BIZ-003 |
| Its conformance claim | CONF-001 only. CONF-003 concerns an engine |
| Running it | OPS-001 to OPS-012 apply to an engine, not to the definitions |

The use case rules in the [standard](README.md) also apply before a Factory can be added to `reference/factories/`. Retired identifiers are not used. The versioning and release rules in CONTRIBUTING describe how this repository is published and are not requirements on a Factory.

## 4. The earlier evaluation

The evaluation made at tag `v0.7.8` (`git show v0.7.8:evolution/evaluation-gtm-factory.md`) proposed ten Lines in three phases. It was written before any industry research. Each Line is kept here as a hypothesis, with a first reading from the repository alone.

| Line | First reading |
| --- | --- |
| `company-definition` | Plausible. The Web Factory already takes `business-strategy` and `capability-profile` as inputs that nothing produces. |
| `market-intelligence`, `positioning-definition` | Open: decision 1. |
| `brand-development` | Depends on decision 2. |
| `offer-definition` | Plausible. The domain model may need a service or use case concept next to the offer, to cover consulting and staffing. |
| `gtm-model-definition` | Needs refinement. It combines segments, channels, motion and hypotheses in one output. |
| `campaign-production`, `campaign-launch` | Too narrow. They assume email. The unit may be a commercial asset and an external activation. |
| `gtm-learning`, `gtm-model-evolution` | May be one Line. They use the same baseline and release pattern as the Web Factory. |

The ten-Line scope is not assumed to be right. The research stage decides what survives.

## 5. Decision 1: where market-intelligence and positioning-definition live

### Facts from the repository

| Item | Today |
| --- | --- |
| Stages in the two Lines | `market.analyze`, `opportunity.identify`, `positioning.define`, `positioning.approve` |
| Line outputs | `market-opportunity-report`, `positioning-statement` |
| Artifacts used only by those Stages | `market-signal`, `market-analysis`, `positioning-proposal` |
| Skills of those Stages | `market.research` (also used by `demand.segment`), `positioning.definition` (used only by them) |
| Consumers of `market-opportunity-report` | Lines `demand-development` and `positioning-definition`, as a Line input. Stage `demand.segment` |
| Consumers of `positioning-statement` | Line `presence-development`, as a Line input. Stages `claims.register`, `presence.plan`, `presence.review` |
| Scenarios that list the Lines | WEB-01 and WEB-02 |
| Web Factory outputs that come from them | `market-opportunity-report`, `positioning-statement` |

`market-opportunity-report` and `positioning-statement` are already declared as Line inputs wherever the Web Factory consumes them, besides being produced inside it.

### Alternatives

**A. Keep them in the Web Factory and let GTM consume the accepted Artifacts.** GTM would take `positioning-statement` as an input from a digital production Factory, while the Web Lines take `business-strategy` from GTM. The two Factories would depend on each other, and the strategy domain would depend on the production domain. Nothing breaks in definitions, but the ownership is inverted.

**B. Move them to the GTM Factory and let the Web Factory consume them.** Dependency direction is one way: GTM produces strategy, positioning and the company inputs, and Web consumes them. The Web Lines that consume the two Artifacts already declare them as inputs, so they need no change. The cost is mechanical and contained:

- Remove two Lines and four Stages from the Web Factory, and the two Artifacts from its outputs.
- Update WEB-01 and WEB-02, the Web graph document and the Web use case document, whose generated metrics change (7 Lines instead of 9, 38 Stages instead of 42, 47 Artifacts instead of 50 and 14 Skills instead of 15).
- The Web Factory is then version 2.0.0, because its outputs and Lines change.
- The move has to happen in one change that also creates the GTM Factory. Otherwise `market-signal`, `market-analysis` and `positioning-proposal` would be used by no Stage and the validator would reject the repository (VAL-016).

**C. A third Factory for strategy, consumed by both.** It would hold only these two Lines. It is compatible with Core, but it fragments a small domain and adds a Factory for two Lines.

### What the validator does not check

A Line input is valid when it is an input of the Line, whether or not any Factory produces it (VAL-003). Moving the Lines would therefore pass validation even if the GTM Factory did not exist. Contract compatibility between Factories is not verified, and a shared Artifact identifier does not schedule or connect anything: it is Operations that supplies an accepted instance as the input of a Run.

### Recommendation

B, executed in one change that creates the GTM Factory with the moved Lines and bumps the Web Factory to 2.0.0. It needs approval before anything changes, and it is not done.

## 6. Decision 2: the brand contract

### Facts from the repository

| Item | Today |
| --- | --- |
| Contract | `brand-profile` 1.0.0, required fields `colors`, `typography`, `tone` |
| Producers in the Web Factory | none, it is always an input |
| Lines that take it as input | `evidence-production`, `knowledge-production`, `presence-development`, `presence-evolution` |
| Stages that consume it | `evidence.compose`, `knowledge.write`, `presence.plan`, `presence.write`, `presence.design`, `change.apply` |
| Stages that use the Skill `brand.composition` | `knowledge.write`, `presence.design`, `presence.write`, `change.apply` |

The definitions do not say which fields a Stage reads. A contract lists only its required fields, so the effect of a change on a consumer cannot be derived from the definitions. Consumers outside this repository (engines and stored instances) cannot be known from it either.

### Alternatives

| Option | Effect |
| --- | --- |
| Keep `brand-profile` as it is and produce it in GTM | No consumer changes. GTM can produce only the applied identity, colors, typography and tone, which is a narrow view of a brand. |
| Add a new upstream `brand-platform` and keep `brand-profile` as the applied identity | Existing consumers are untouched. GTM produces the platform (purpose, values, voice, messages) and a Stage derives `brand-profile` from it. One more contract. |
| Extend `brand-profile` with new required fields | Every producer and every stored instance must change, and the six Stages above are affected by a contract they cannot check. Adding fields to a shared contract is not harmless. |
| A composite contract that contains the platform and the profile | Avoids a new type, but consumers receive more than they need, and the two parts cannot be accepted separately. |

### Recommendation

The upstream `brand-platform`. It keeps `brand-profile` 1.0.0 for its four Lines, and the new contract is owned by the Factory that produces it. It needs approval and is not done.

## 7. Open for later stages

- Industry research with primary sources, a capability matrix, the common production model and a comparison with the ten Lines above.
- The domain model for commercial production, which Artifact contracts it needs, and which concepts stay inside composite contracts.
- Per-element production (several segments, offers, campaigns or messages): whether composite Artifacts and separate Runs are enough, or a minimal limitation can be reproduced. Core defers cardinality, and no construct is assumed.
- How GTM would give commercial requirements to a Media Factory, which does not exist yet.
- Which operational requirements can be tested without an engine.
- The reference scenarios, including the ones where the model fails.

## 8. Decisions requested

1. Decision 1: approve alternative B, or choose A or C.
2. Decision 2: approve the upstream `brand-platform`, or choose another option.

Until both are decided, no definition is written and neither Core nor the Web Factory is changed.
