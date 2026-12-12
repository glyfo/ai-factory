# Factory Business Output Model

Status: explanatory architectural reference. It adds no entity, field, schema or validator rule. The normative sources are [the specification](specification.md) for definitions and the [Operations contract](operations.md) for execution records. This document explains how the business meaning of production relates to them, and the [use case standard](../reference/use-cases/README.md) requires every use case to follow it.

## Purpose

AI Factory produces Artifacts. A business cares about what the Artifacts change. The Business Output Model names the relationship between six ideas so that they are never confused.

```text
Business purpose
  → production objectives
    → produced Artifacts
      → business deliverables
        → business acceptance
          → observed outcomes
```

The chain is a way to read a Factory, not an execution model. Nothing in it is a new entity.

## Concepts

| Concept | Meaning | How it is represented |
| --- | --- | --- |
| Business purpose | Why the Factory exists, in terms of value to the business. | The Factory `purpose` text and the business value section of a use case. Never a field of its own. |
| Production objectives | What must be produced to serve the purpose. | The `objective` of each Stage, and in a use case document the objective of each Line. A Line has no objective field. |
| Produced Artifacts | Every materialized production result. | Artifacts. A result is always an Artifact. |
| Business deliverables | The Artifacts handed over, published or delivered. | A role of an Artifact, declared as an output of a Line and its Factory. A deliverable is not a separate entity. |
| Business acceptance | A business role decides that a result serves its purpose. | A Stage acceptance criterion, usually with a human gate, and the Artifact that records the decision. |
| Observed outcomes | Results seen in the market after delivery, over time. | Observation Artifacts that Operations supplies to a later Run. The Factory never declares an outcome achieved. |

## Specified, implemented, observed

Three claims look alike and are different. A document that makes one of them says which.

| Claim | Meaning | Where it is established |
| --- | --- | --- |
| Specified | A definition or contract says what must happen. | The repository definitions and the specification. |
| Implemented | A runtime does it. | An Operations implementation, outside this repository. |
| Observed | The business saw the result. | Observations of the real world, outside this repository. |

This repository establishes only what is specified. A document must not present a specified capability as implemented, or an intended value as an observed outcome. Business value is described separately from technical results: a built and published site is a technical result, and what it did for the business is an outcome.

## Three kinds of evaluation

| Evaluation | Question | Typical Artifacts |
| --- | --- | --- |
| Technical acceptance | Does the result satisfy its technical and functional requirements? | A report of measured checks. |
| Business acceptance | Does the result serve its business purpose and quality bar? | A recorded decision of a business role. |
| Business outcome evaluation | Did the delivered result contribute to observed results over time? | An evaluation built from observations. |

Technical acceptance does not imply business acceptance, and neither guarantees an outcome. Outcomes may need observations collected after the Run that produced the asset has ended. They enter a later Run as an Artifact that refers to the earlier release. This is the fifth validation level in the [validation levels](../conformance/validation-levels.md), and it cannot be executed in this repository.

## Guidance

These are explanatory rules. The use case standard and tests enforce the parts that can be checked.

1. A materialized result is an Artifact. Do not add an entity, a field or a schema for a business concept.
2. State business value separately from technical output.
3. Do not treat production success as business success. A report never declares authority, trust or demand achieved.
4. Missing evidence is a business gap. Never fill it with a claim the facts do not support.
5. Read indicators against objectives. Volume, raw traffic or technical performance alone do not measure value.
6. Keep domain concepts such as pages, articles, customers or campaigns in domain Artifact contracts, not in the core.

## Relation to the other models

| Model | What it contributes to business output |
| --- | --- |
| Factory Definition | The Factory purpose and outputs, the Artifacts, and the acceptance criteria. |
| Factory Operations | The records of decisions, the release, and the observations that arrive later. |
| Factory Business Output | The meaning that connects them: purpose, deliverables, acceptance and outcomes. |

The models are described in [models.md](models.md#architectural-models).

## Out of scope

The model does not define how value is measured in money, what an indicator is in a domain, or which tool collects observations. A use case documents the indicators it needs, and a runtime collects them.
