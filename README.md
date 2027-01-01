# AI Factory Core

**An open specification for building a company's work as AI factories.**

Version 0.7.24. This is the version of Core: the specification and its conformance framework. Each Factory has its own version, in its `factory.yaml`, and Factories are used from `main`. Read a released version of Core from its tag, `v` followed by the version.

An **AI Factory** is a written definition of one part of a company's work: **what** it produces, **from what**, and **when the result is accepted**. It does not say how the work is executed. Models, agents, scripts and people are chosen by the engine that runs it.

This repository holds the specification and the validator that checks a definition against it. It is not an engine, and it holds no factory and no company data.

**Contents:** [Why](#why) · [How a factory is built](#how-a-factory-is-built) · [A company built from factories](#a-company-built-from-factories) · [The human role](#the-human-role) · [Principles](#principles) · [Get started](#get-started) · [Documentation](#documentation-map)

## Why

AI can do a large part of the work of a company. Left in chats and loose agents, that work cannot be repeated, checked or improved, and a person has to drive every step. Written as factories, it can be validated, run by any conforming engine and improved version by version.

## How a factory is built

| Part | What it is |
| --- | --- |
| Factory | One business purpose, such as selling or invoicing. It organizes Lines. |
| Line | A production flow: input Artifacts become output Artifacts. |
| Stage | One transformation, with an objective and acceptance criteria. |
| Skill | A reusable technique that a Stage uses, written as instructions. |
| Artifact | Any input or result, with a contract. |

No file says in which order the Stages run. The order follows from the Artifacts each Stage needs:

```mermaid
flowchart LR
    A([source-document]) --> B[brief.extract] --> C([brief])
    C --> D[plan.design]
    E([style-guide]) --> D
    D --> F([plan]) --> G[plan.review<br/>a person approves] --> H([approved-plan])
    H --> I[package.build] --> J([package])
    C --> I
```

This is the smallest complete example, in `conformance/tests/fixtures/example/`.

## A company built from factories

A company is not one large factory. It is several, each with its own purpose, owner and version. They connect through Artifacts: what one factory produces is an input of another. No factory calls another.

For example, sixteen factories cover a whole company:

| Area | Factory | Purpose |
| --- | --- | --- |
| Direction | Company | Say what the company is, where it goes and which rules it follows. |
| | Research | Support decisions with evidence that can be traced. |
| | Market | Decide where to compete and which customer to serve. |
| | Product | Decide what is sold, at what price and with what promise. |
| Demand | Brand | Make the company recognizable and consistent. |
| | Presence | Be found and trusted through the website and its content. |
| | Media | Produce content that explains and attracts. |
| | Sales | Turn interest into agreements. |
| | Customer | Give every customer an answer and keep them with the company. |
| Delivery | Delivery | Deliver what was sold, on time and accepted. |
| | Supply | Have on time what the company buys and uses. |
| | Quality | Make what is produced meet the required level at the right cost. |
| Operation | Finance | Invoice, collect, pay and know how much money there is. |
| | People | Have the right people, ready to work. |
| | Technology | Keep the tools of the company working and protected. |
| | Compliance | Operate and pay only with what is in order. |

The main path from a decision to money, with the Artifact that connects each pair:

```mermaid
flowchart LR
    Company -->|business-strategy| Market
    Research -->|market-report| Market
    Market -->|positioning-statement| Product
    Product -->|offer-catalog| Sales
    Market -->|ideal-customer| Sales
    Customer -->|work-request| Sales
    Sales -->|sales-agreement| Delivery
    Delivery -->|accepted-work| Finance
    Finance -->|cash-position| Company
```

A definition says which Artifacts a Line needs, not when it starts. Starting a Line when its input arrives is the job of the engine, under its start policy (OPS-016).

"Company" is not an entity of Core, and Core requires no particular set of factories. Each factory is defined in its own repository.

## The human role

The aim is that people direct the company instead of operating each step: they receive results, exceptions and the decisions that are theirs.

| People | Where the specification says it |
| --- | --- |
| Decide what is produced and what counts as good enough. | The purpose of a Factory and the acceptance criteria of each Stage. |
| Take the decisions that must not be automated. | A human gate: a Stage with `executor: human` (OPS-011, OPS-014). The Run waits for the person (OPS-002). |
| Judge whether a result serves the business. | [Business acceptance](spec/business-output.md). |
| Improve the factory. | [Evidence](spec/models.md#engineering-operations-and-evolution) leads to a new version of a definition. |

## Principles

- **Define what, not how.** A definition names no model, vendor or runtime.
- **Artifacts connect everything**, inside a factory and between factories.
- **Nothing is done until it is accepted.**
- **What changes over time is said.** An Artifact type may be a `state` or a `fact` about a subject (DEF-052, DEF-053, OPS-017). See [models.md](spec/models.md#state-that-changes-over-time).
- **Improvement is a new version.** A running Stage does not change how it executes.

## Get started

Python 3.10 or later, and no dependencies.

```bash
python3 conformance/check.py
```

It validates every definition and runs every test. CI runs it on every push.

| If you want to | Start with |
| --- | --- |
| Define an AI Factory | The example above, then the [Factory Definition model](spec/specification.md#5-factory-definition-model). Run the validator on your files. |
| Build an engine that runs factories | The [Operations requirements](spec/specification.md#7-factory-operations-contract) and [operations.md](spec/operations.md). |
| Understand the models | [models.md](spec/models.md): Definition, Operations and Business Output. |
| Change the specification | [CONTRIBUTING.md](CONTRIBUTING.md) and the [conformance framework](conformance/README.md). |

## Documentation map

Every rule has one authoritative document. Other documents link to it instead of restating it.

| Topic | Authoritative document | Status |
| --- | --- | --- |
| Definition format, validation rules, Operations requirements | [specification.md](spec/specification.md) | Normative |
| Models, entity boundaries, lifecycle, principles | [models.md](spec/models.md) | Explanatory |
| Runs, Artifact instances, evidence | [operations.md](spec/operations.md) | Contract |
| Executors, human gates, attempts | [stage-contract.md](spec/stage-contract.md) | Contract and proposals |
| Records, views, OpenTelemetry mapping | [observability.md](spec/observability.md) | Contract |
| Business purpose, deliverables, acceptance, outcomes | [business-output.md](spec/business-output.md) | Explanatory |
| Portable Artifact packages (`.aifact`) | [artifact-package.md](spec/artifact-package.md) | Explanatory, with requirements in the specification |
| Validation levels, how requirements are verified | [validation-levels.md](conformance/validation-levels.md), [traceability.md](conformance/traceability.md) | Conformance |
| Metrics and test results by validation level | [validation-report.md](conformance/validation-report.md) | Generated |
| Versions and releases | [CONTRIBUTING.md](CONTRIBUTING.md#versions-and-releases) | Process |

## Repository layout

```text
ai-factory/
├── VERSION          The single version of everything in the repository
├── README.md        This file
├── AGENTS.md        Where an agent starts
├── CHANGELOG.md     One entry per release
├── CONTRIBUTING.md  How to change the repository
├── SECURITY.md      How to report a vulnerability
├── LICENSE          Apache License 2.0
├── requirements.txt No dependencies, on purpose
├── spec/            The specification
│   ├── specification.md   The normative specification
│   ├── models.md          The three models
│   ├── operations.md      The Operations contract
│   ├── business-output.md The Business Output model
│   ├── artifact-package.md The AIFact package (.aifact)
│   └── schemas/           JSON Schema contracts
├── conformance/     The tools and tests that check the specification
│   └── tests/             Tests by validation level
└── reference/         Neutral examples of the Artifact package format
    └── packages/          Example AIFact packages
```

Every directory has a `README.md`. To find the rule for something, use the [documentation map](#documentation-map).

## License

[Apache License 2.0](LICENSE). External material is in [references.md](spec/references.md).
