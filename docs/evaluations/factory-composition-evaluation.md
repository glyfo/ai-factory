# Factory composition evaluation

> Status: temporary proposal. This document is not part of the stable AI Factory Specification.

## Decision to evaluate

Evaluate whether AI Factory should use a reusable composition standard for connecting specialized Factory through Artifacts and Factory Operations.

The proposal uses three Factory:

```text
market-intelligence
marketing-media
web-experience
```

The proposal does not add an entity to the AI Factory Definition. It uses Factory, Line, Stage, Skill, Artifact, and Run as already defined.

## Problem

Several production areas need the same feedback loop:

```text
collect signals
  → produce work
  → release work
  → measure results
  → improve the next version
```

If each Factory implements this loop independently, contracts, quality checks, and routing policies will diverge. The composition standard aims to share the contracts and policies while keeping each Factory responsible for one production purpose.

## Proposed composition model

```text
Market signals
  → market-intelligence
  → signal reports
  → Factory Evolution
  → strategy change proposal
  → Factory Engineering
  → approved strategy version
  → marketing-media and web-experience
  → production and release evidence
  → Factory Evolution
```

Factory Operations creates a Run when it receives a production request. A Factory does not invoke another Factory directly.

```text
production-request
  → Factory Operations
  → Run for a versioned Factory Line
  → output Artifacts
```

## Factory responsibilities

| Factory | Purpose | Main outputs |
| --- | --- | --- |
| `market-intelligence` | Collect and normalize market, audience, search, channel, and competitor signals. | `market-signal-report`, `audience-feedback-report`, `search-demand-report` |
| `marketing-media` | Plan, produce, approve, and publish marketing communication. | `campaign-package`, `approved-content-package`, `publication-evidence`, `site-change-request` |
| `web-experience` | Build, validate, release, and measure website changes. | `site-release`, `website-health-report`, `website-improvement-proposal` |

## Shared contracts

The following Artifact contracts are candidates for reuse across Factory:

```text
signal-report
quality-report
approval-record
production-request
performance-report
change-proposal
```

Specialized Artifact types can extend a shared contract when they need domain-specific fields.

```text
signal-report
├── market-signal-report
├── audience-feedback-report
├── channel-performance-report
├── website-health-report
└── competitor-observation-report
```

Every signal report needs a source, observation time, scope, confidence, impact, evidence, and recommended action.

```yaml
id: market-signal-report-001
type: market-signal-report
version: 1.0.0
source: search-demand
observed_at: 2026-12-04T00:00:00Z
scope:
  audience: operations-leaders
  channel: search
signal:
  category: opportunity
  observation: Search demand increased for AI workflow governance.
  confidence: 0.82
  impact: high
evidence:
  - source-reference-001
recommendation:
  action: evaluate-content-theme
  target: content-strategy
```

## Standard request contract

`production-request` is an integration Artifact. Factory Operations translates it into a Run.

```yaml
id: production-request-001
type: production-request
target:
  factory: marketing-media
  line: content-produce
  version: 1.0.0
inputs:
  - approved-campaign-001
  - brand-profile-003
  - content-strategy-011
  - channel-policy-004
requested_outputs:
  - approved-content-package
```

## Composition policies

Composition policies decide which request Factory Operations creates from accepted evidence. They do not change a strategy or a Factory Definition.

```yaml
id: strategy-routing-policy
version: 0.1.0
rules:
  - when:
      signal.category: opportunity
      signal.impact: high
      signal.confidence_at_least: 0.75
    create_request:
      factory: marketing-media
      line: campaign-plan

  - when:
      signal.category: website-experience
      signal.impact: high
    create_request:
      factory: web-experience
      line: website-improve

  - when:
      signal.category: strategic-change
    escalate_to: factory-engineering
```

## Strategy boundary

Factory Engineering consumes evidence and publishes versioned strategy Artifacts. It does not change a strategy during a Run.

```text
signal reports
  → strategy-change-proposal
  → review and validation
  → approved strategy version
```

Candidate strategy Artifacts are:

```text
brand-profile
audience-model
content-strategy
channel-policy
website-strategy
```

## Questions to evaluate

1. Does `production-request` belong as a reusable Artifact contract, or should it remain an Operations-only record?
2. Should `market-intelligence` be a Factory, or should market sensing remain a Line inside each domain Factory?
3. Which fields must every `signal-report` contain to support routing without making the contract too rigid?
4. Which decisions can a composition policy route automatically, and which always require human approval?
5. Do `marketing-media` and `web-experience` have distinct enough ownership, cadence, and release policies to remain separate Factory?
6. When a strategy Artifact changes, which existing content or site releases need reevaluation?
7. How should a policy identify the exact Factory and Line version that a new Run must execute?
8. What evidence threshold is sufficient to classify a signal as tactical, campaign-level, or strategic?

## Evaluation criteria

Approve the composition model only if it meets these criteria:

| Criterion | Evidence required |
| --- | --- |
| Reuse | Two Factory consume the same shared Artifact contract without adaptation. |
| Traceability | A Run records the request, input Artifact instances, selected definition versions, outputs, and evidence. |
| Isolation | A failure in one Factory does not modify another Factory's approved definition or release. |
| Governance | Policies identify which routes are automatic, require approval, or require escalation. |
| Evolution | Evidence can propose a new strategy version without changing the active version. |
| Simplicity | A new Factory can join by implementing shared contracts rather than duplicating the feedback loop. |

## Initial recommendation

Keep this proposal outside the stable specification until one end-to-end composition is validated:

```text
market-intelligence
  → market-signal-report
  → production-request
  → marketing-media
  → approved-content-package
  → site-change-request
  → web-experience
  → site-release and performance evidence
```

If that path needs stable shared contracts and routing policies, promote the validated parts into the AI Factory Specification. Otherwise, keep the composition local to the participating Factory.
