# AI Factory Core

**The specification for defining AI Factories.**

Version 0.7.22. This is the version of Core: the specification and its conformance framework. Each Factory has its own version, in its `factory.yaml`, and Factories are used from `main`. Read a released version of Core from its tag, `v` followed by the version.

## Why it exists

AI can now do a large part of the work of a company. Left as chats and loose agents, that work cannot be repeated, checked or improved, and a person has to drive every step.

This specification gives that work one form: a definition that says **what** must be produced, **from what**, and **when the result is accepted**. How it is executed (models, agents, scripts or people) is left to the engine, so it can change without rewriting what the business wants.

## The company it has in mind

This section says where the specification is heading. It adds no requirement.

- A company runs as a set of factories, each like a department: it receives inputs, produces results and hands them to other factories as Artifacts.
- Work starts from what happens (a request arrives, a date is reached, a result is accepted), not from a person asking in a chat.
- The owner receives results, exceptions and the decisions that are theirs to take, instead of operating each step.

"Company" and "department" are not entities of Core. Core defines factories. Starting work between them is the job of an engine, under its own start policy (OPS-016).

## The human role

| People | Where the specification says it |
| --- | --- |
| Decide what is produced and what counts as good enough. | The purpose of a Factory and the acceptance criteria of each Stage. |
| Take the decisions that must not be automated. | A human gate: a Stage with `executor: human` (OPS-011, OPS-014). The Run waits for the person (OPS-002). |
| Judge whether a result serves the business. | [Business acceptance](spec/business-output.md). |
| Improve the factory. | [Evidence](spec/models.md#engineering-operations-and-evolution) leads to a new version of a definition. A running Stage does not change its own way of executing. |

## The ideas that matter most

Read these first, whether you are a person or an agent.

1. **Define what, not how.** A definition names no model, tool vendor or runtime.
2. **Artifacts connect everything.** Every input and result is an Artifact with a contract. The order of the Stages follows from them.
3. **Nothing is done until it is accepted.** Each Stage states its acceptance criteria.
4. **People decide at gates.** A decision is recorded, and is not replaced by an agent.
5. **What changes over time is said.** An Artifact type may be a `state` or a `fact` about a subject (DEF-052, DEF-053, OPS-017). See [models.md](spec/models.md#state-that-changes-over-time).
6. **Improvement is a new version.** Operations records what happened, and the definition changes by release.

## What it is

An **AI Factory** is a production system defined with this specification. Its definition can be checked by a validator and run by any engine that follows the specification. It is made of five kinds of file.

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
