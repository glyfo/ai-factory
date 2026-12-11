# Use case: produce and maintain a company website

Status: reference example. It shows how to model a long-lived product, a company website, with the five AI Factory Definition entities. It is a specification, not a runtime. The definitions are in `factories/web/`.

## Why three Lines

A website is not produced once. It is built, then changed, then checked, and the checks produce the next change. One Line cannot hold that cycle, because a Line has a start and an end. Each phase has different inputs and outputs, so each is its own Line. Artifacts connect them.

| Line | Receives | Delivers | Question it answers |
| --- | --- | --- | --- |
| `website-production` | `company-brief`, `brand-profile` | `site-release`, `quality-report` | How do we build the first release? |
| `website-maintenance` | `change-request`, `site-baseline`, `brand-profile` | `site-release`, `quality-report` | How do we apply one change safely? |
| `website-audit` | `site-release`, `brand-profile` | `site-audit-report`, `change-request` | What should change next? |

```text
company-brief ─▶ website-production ─▶ site-release ─▶ website-audit ─▶ change-request
                                            ▲                                  │
                                            │                                  ▼
                                      site-release  ◀─ website-maintenance ◀───┘
                                                         (also takes site-baseline)
```

The cycle closes through Artifacts: the audit produces a `change-request`, and maintenance consumes it. No Line knows another Line exists.

## Stages

`website-production`

```text
site.plan       <- company-brief, brand-profile
content.write   <- site.plan, brand-profile
design.define   <- site.plan, brand-profile
site.build      <- site.plan, content.write, design.define
site.evaluate   <- site.build, brand-profile
site.release    <- site.build, site.evaluate
```

`content.write` and `design.define` consume the same plan and have no dependency on each other, so a runtime can run them in parallel. No Stage declares that. It follows from the Artifacts.

`website-maintenance`

```text
change.plan     <- change-request, site-baseline
site.update     <- change.plan, site-baseline, brand-profile
site.evaluate   <- site.update, brand-profile
site.release    <- site.update, site.evaluate
```

`website-audit`

```text
site.audit      <- site-release, brand-profile
change.propose  <- site.audit
```

Run `python3 scripts/validate_definitions.py --graph` to print every inferred graph.

## What the example demonstrates

| Pattern | Where |
| --- | --- |
| **Stage reuse across Lines.** `site.evaluate` and `site.release` appear in both production and maintenance. The Stage is the same contract, and each Line supplies its providers. | `website-production`, `website-maintenance` |
| **Artifact reuse across Factories.** `site.evaluate` produces `quality-report`, the type the Media Factory already uses. `brand-profile` and the Skills `brand.composition` and `quality.assessment` are shared too. | `web` and `media` |
| **Skill reuse.** `copy.writing` serves both `content.write` and `site.update`. `change.analysis` serves both `change.plan` and `change.propose`. A Skill never names a Stage. | `skills/web/` |
| **Human gate.** `site.release` has `executor: human`. The decision, the role and the evidence are in its acceptance. | `site.release` |
| **Deterministic Stage.** `site.build` is `deterministic` with `executor: logic`: the same inputs give the same build. | `site.build` |
| **Parallel branches from Artifacts.** No `depends_on`. | `content.write`, `design.define` |
| **Evolution loop.** The audit turns findings into a request that maintenance applies. | `website-audit` |

## Modeling decisions

- **A Line cannot receive and produce the same Artifact type.** Maintenance consumes the published site and produces a new `site-release`. If it also received `site-release`, consumers would have two providers for it. The Line receives a `site-baseline`, the published site as the starting point for a change, and delivers the new `site-release`. Factory Operations decides which `site-release` instance becomes the baseline.
- **Release is its own Stage.** `site.release` records the approval and publication. Building and evaluating a site never publish it. The human decision is explicit and has evidence: the `quality-report` it references.
- **Evidence is an Artifact when a Stage produces it.** `quality-report` and `site-audit-report` are Artifacts. Cost and attempt results are Operations records.
- **A change is data.** `change-request` is an Artifact, so a person, an audit or another Factory can raise it. A Line does not care who.
- **No hosting, framework or provider in any definition.** The definitions say what a build, a release and an audit are. A runtime decides how.

## Extending the example

- A second audit cadence (accessibility weekly, content freshness monthly) is a second Line with the same Stages, or the same Line with different Runs. Operations schedules Runs. The definition does not.
- A localized site is a new Line that consumes `site-build` and produces a translated `site-build`. It needs a distinct output type, as in the first decision above.
- Per-page parallel work needs cardinality, which is deferred. See the open questions in [core-domain.md](../core-domain.md).
