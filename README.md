# AI Factory Core

**The specification for defining AI Factories.**

Version 0.7.21. This is the version of Core: the specification and its conformance framework. Each Factory has its own version, in its `factory.yaml`, and Factories are used from `main`. Read a released version of Core from its tag, `v` followed by the version.

## What it is

AI Factory Core is a specification for defining an **AI Factory**: a production system whose definition says what a business wants produced and when the result is accepted, and not how it is executed. A factory definition can be checked by a validator and run by any engine that follows the specification.

A factory definition is made of five kinds of file.

| Kind | In one line |
| --- | --- |
| Factory | Organizes Lines around a business purpose. |
| Line | Turns input Artifacts into output Artifacts through Stages. |
| Stage | One transformation, with an objective and acceptance criteria. |
| Skill | A reusable technique, written as instructions. |
| Artifact | Any production result, with a contract. |

Core has three models: the **Factory Definition** model (what you write), the **Factory Operations** model (what an engine must record and decide when it runs a definition) and the **Factory Business Output** model (how the business meaning of the result is described). They are explained in [models.md](spec/models.md).

This repository is a specification and the tools that check it. It is not an engine: it contains no runtime, model adapter or storage.

## Who it is for

| If you want to | Start with |
| --- | --- |
| Define an AI Factory | The example below, then the [Factory Definition model](spec/specification.md#5-factory-definition-model) in the specification. Run the validator on your files. |
| Build an engine that runs factories | The [Operations requirements](spec/specification.md#7-factory-operations-contract) and [operations.md](spec/operations.md). |
| Improve the specification | [CONTRIBUTING.md](CONTRIBUTING.md) and the [conformance framework](conformance/README.md). |

## A factory in four steps

The smallest complete example is the conformance fixture, in `conformance/tests/fixtures/example/`.

1. `brief.extract` reads a `source-document` and produces a `brief`.
2. `plan.design` reads the `brief` and a `style-guide` and produces a `plan`.
3. `plan.review`, a human gate, approves the plan and produces an `approved-plan`.
4. `package.build`, a deterministic step, builds the `package` from the approved plan and the brief.

No file says in which order the Stages run. The order follows from the Artifacts each Stage needs, and `python3 conformance/validate_definitions.py --root conformance/tests/fixtures/example --graph` prints it.

## Things that change, and Lines that start

An Artifact type may say whether it is a `state` or a `fact`, and about what (DEF-052, DEF-053): which instance is current follows from that (OPS-017). No definition says which Line comes next. An engine may start a Line under a start policy of its own, with inputs of the same subject (OPS-016). See [models.md](spec/models.md#state-that-changes-over-time). These requirements are listed as not yet released in the [changelog](CHANGELOG.md).

## Repository layout

```text
ai-factory/
├── VERSION          The single version of everything in the repository
├── README.md        This file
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

## Check the repository

Python 3.10 or later, and no dependencies.

```bash
python3 conformance/check.py
```

It validates every definition and runs every test. CI runs it on every push. [CONTRIBUTING.md](CONTRIBUTING.md) has the steps for each kind of change.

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

## Factories

This repository holds the general definition only. Factories are defined in their own repositories, in this format.

## License

[Apache License 2.0](LICENSE). External material is in [references.md](spec/references.md).
