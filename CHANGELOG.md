# Changelog

## 0.7.24

The README is reorganized: it says first what a factory is, and then how a company is built from factories.

### Changed

- README: definition at the top, contents, how a factory is built, a company built from factories with an example of sixteen and how they connect, the human role, principles and how to start.

No definition, record or requirement changes.

## 0.7.23

The README says what the specification is for.

### Added

- README: why the specification exists, the company it has in mind, the human role and the ideas that matter most. It adds no requirement.
- `AGENTS.md`: where an agent starts.

No definition, record or requirement changes.

## 0.7.22

An Artifact type can say what it is about, and Operations can start a Line from an accepted Artifact.

### Added

- **DEF-052, DEF-053**: an Artifact type may declare `kind` (`state` or `fact`) and then the `subject` it is about. Both are optional.
- **OPS-016**: Operations may start a Line on its own under a start policy, with inputs of the same subject, once per starting instance, with a chain limit, telling a person of a failure.
- **OPS-017**: which instance of a state is current, and that facts do not replace one another.
- **OPS-018**: an action outside the Factory is recorded and not repeated unchecked.
- `models.md` explains state that changes over time with four roles of Artifact.

### Compatibility

Every definition and record written for 0.7.21 stays valid. A validator or engine that keeps its own copy of the Artifact schema rejects `kind` and `subject` until it takes this version.

## 0.7.21

A requirement of Operations is made precise. No validation rule or record schema changed.

### Changed

- **OPS-014**: a human gate with several inputs binds the decision to all of them, and one with several outputs takes each output from the person. The reference Factories have seven such gates and the text did not say how they work.
- `stage-contract.md` no longer says that the approver role comes from the Stage definition, which has no field for it.

### The repository holds only the general definition

- The Factories, Skills, Artifact contracts and use case documents of `reference/` are removed, with the two example packages that came from them. Each Factory lives in its own repository.
- The tests of those Factories and scenarios are removed. Factory conformance and scenario representability are no longer run here.

### Compatibility

An engine that binds a decision to one input only does not meet OPS-014.

## 0.7.20

Two record schemas changed. No definition and no validation rule of definitions changed.

### Changed (breaking for Run records)

- **OPS-013**: `definition_digest` is required in a Run record. Without it, the definitions a Run used cannot be shown.

### Changed (Evidence records)

- **OPS-010**: an Evidence record targets an Artifact instance or an Attempt, exactly one. A rejected or failed Attempt that produced no Artifact instance now has Evidence of its own, which it could not have before. It may carry `rating`, `author`, `source` and `comment`, the fields that the feedback section of observability already described.
- `recorded_at` has the same timestamp pattern as the other records, so that a validator that ignores `format` still rejects a value that is not a time.

### Compatibility

An implementation has to take the new `run` and `evidence` schemas. A Run record written without `definition_digest` no longer validates. An Evidence record written for 0.7.19 stays valid when its `recorded_at` is a timestamp with a time zone.

## 0.7.19

Definitions have names for people. No validation rule, requirement of Operations or record schema changed.

### Changed (breaking for definitions)

- **DEF-006**: a Factory, a Line, a Stage, a Skill and an Artifact type have a `name`, a short title for people of at most 80 characters. A name is for reading and never identifies: every reference still uses the id. Until now a Line had only an id, and a Stage, a Skill and an Artifact type had an id and a sentence.
- A Line also has a `description`, one sentence that says what it is for (DEF-020).
- The schemas `line`, `stage`, `skill` and `artifact` require them, so a definition without a `name` is rejected by VAL-001.
- Every definition of `reference/` and of the conformance fixture has its name, and every Line has its description. The names of the Stages follow the form "Verb and object" and were derived from the ids, and the descriptions of the Lines were written by hand. They are a first reading text that a Factory owner is expected to refine.
- The seven example packages carry the new contract, so their manifests and archives were rebuilt.

### Compatibility

An implementation that reads the schemas has to take the new ones, and a Factory written against 0.7.18 has to add the names before it validates. A package that carries a contract without a `name` fails the definition layer of validation. Instances, Runs and records are unchanged.

## 0.7.18

The Operations records have schemas, and three gaps that a first implementation found are settled. No validation rule and no Factory definition changed, and every instance and package written against 0.7.17 is still valid.

### Added

- **Schemas for the Operations records**: `run`, `stage-execution` and `attempt` in `spec/schemas/`, from the minimum content of the observability reference. A Run carries the Factory and Line with their versions, the inputs, the start and the end, an optional cost and a `definition_digest`, the SHA-256 of the definitions it started with, so that a change of a definition during a Run can be detected. An Attempt carries its executor entries (a `confidence` only for an agent and a `role` for a person), the verdict of each criterion with its source, the instances it read and produced, and its cost and tokens. OPS-013 requires them, and requires that a cost, a token count or a time that is not known is absent and never zero.
- **DEF-017**: a Stage that does not declare its executor has `logic` when its mode is `deterministic` and `agent` otherwise.
- **OPS-014**: a human gate produces its output through its decision, supplied by the person or carried forward from the approved input, and the output meets its contract like any other.
- **OPS-015**: when acceptance refuses an input, the Attempt is still recorded, with the outcome `failed` and an executor entry of `logic` with the result `refused`.
- `test_records.py`: valid and invalid Run, Stage execution and Attempt records, with the cases that the schemas must reject.

### Changed

- The examples of `operations.md` cover the five record types, and a test validates each against its schema.
- The schema subset of the validator accepts the keywords that the new schemas use.

### Found by an implementation

These came from running a Line on a first implementation, with a Factory that has no business domain. They are the reason the schemas were not published before it ran: an Attempt is written once and never replaced, and a Stage that must run again is derived from a changed input and does not need a `blocked` or `superseded` state.

## 0.7.17

AI Factory Core holds no implementation of the package format. No requirement, schema, validation rule or Factory definition changed.

### Removed

- `conformance/aifact.py`, the tool that read, validated, packed, unpacked and accepted packages, and the tests that ran it. Reading and producing packages is the work of an implementation, such as Atom, and not of Core. It stays in git history and in the tags `v0.7.15` and `v0.7.16`.

### Changed

- The requirements PKG-001 to PKG-014 are traced as `implementation`, except the ones that Core can check without a tool: the format and the layout of the example packages (PKG-001 to PKG-004), the contract of a Factory carried by an example (PKG-006) and the forms of origin (PKG-013). `spec/artifact-package.md` has a section on implementations that says what Core has and what it does not.
- `conformance/tests/test_packages.py` checks the material Core owns: the example packages as fixtures (first entry, manifest schema, inventory digests, same files as the working directory), the origin schema, the contracts on their own and the schema subset of the validator.
- The packaging determinism is no longer tested by Core. The examples stay as fixtures, and an implementation is expected to pack them to the same bytes.

### Compatibility

Documentation, tests and one removed script. Instances and packages written against 0.7.16 are unchanged. Anyone who ran `conformance/aifact.py` needs an implementation of the format instead.

## 0.7.16

Closes the limits that 0.7.15 left open in the package tooling. No requirement and no validation rule changed, and no Factory definition changed.

### Changed

- **Schema subset.** The validator and the package tool evaluate more of JSON Schema: `number`, `boolean` and `null` types, `const`, `maximum`, `maxLength`, `maxItems`, `uniqueItems`, `anyOf`, `allOf` and `not`, besides the keywords of 0.7.15. A keyword outside the subset is still reported as not evaluated and never passed silently.
- **CI runs on Linux and macOS.** The examples under `reference/packages/` are packed on one system and checked on the other, so the claim that the same content packs to the same bytes is tested on both.
- The specification no longer names the repository in its header. It states only the version.

### Not done

- The name `.aifact` was searched in extension databases, PyPI, npm, GitHub and public trademark search results, and no use was found. The official trademark registers (USPTO, EUIPO and others) were not queried, so the name is not cleared. A formal search is a decision for whoever publishes the format.
- The tool still evaluates a subset of JSON Schema, not all of it.

## 0.7.15

Artifacts can be packaged and produced without a Factory. An Artifact is a unit of production that has a contract, and a Factory is one mechanism to produce it, not a prerequisite. No Factory definition, Line, Stage or Skill changed, and every existing Artifact instance is still valid.

### Added

- **AIFact package** (`.aifact`): a ZIP archive that carries one Artifact with its contract, content and optional evidence. Section 9 of the specification (PKG-001 to PKG-014), `spec/artifact-package.md` and the schema `spec/schemas/aifact-manifest.schema.json`. The first entry is a `mimetype` file, as in EPUB and OpenDocument, so the format is recognized without its extension. The extension is `.aifact` because `.afa` belongs to another archiver. The media type is `application/vnd.ai-factory.artifact+zip`.
- **Reference tool** `conformance/aifact.py`: `create`, `seal`, `validate`, `inspect`, `accept`, `pack` and `unpack`, with the standard library only. It reports package, integrity, definition, content and provenance separately, and says that acceptance, operational and business validation were not evaluated.
- **Origin of an Artifact instance.** `produced_by` is a Factory execution, `direct`, `imported` or `unknown`. An Artifact that no Factory produced no longer needs an invented Run, and an unknown origin stays unknown. The instance can carry a `digest`.
- **DEF-051**: an Artifact definition is valid on its own, and `validate_definitions.py --artifact` validates one.
- **Seven example packages** in `reference/packages/`, neutral and invented: single Markdown, structured JSON with a schema, hybrid, composite with binary content, a website, and two produced by Factories (`business-strategy` and `positioning-statement`), taken by the GTM and the Web Factory through their contracts.
- **Tests** in `conformance/tests/test_packages.py`, including unsafe archives that are built by the tests and not stored: path traversal, absolute paths, duplicate entries, symbolic links, compression bombs, size and entry limits, unsupported compression, altered digests and a package that must not run its content.

### Changed

- **VAL-016** covers Skills only. An Artifact that no Stage uses is a valid contract (DEF-051). The error `Artifact '<id>': not used by any Stage` is no longer reported, so the validator accepts more definition sets than before and rejects none that it accepted.
- The schema subset of the validator supports `integer`, `minimum` and `oneOf`.

### Compatibility

Additive. The Factory form of `produced_by` has the same fields, so every instance written against 0.7.14 conforms. A tool that relied on the validator to report an unused Artifact has to check that itself.

## 0.7.14

The GTM Factory defines the brand. No Core requirement or validation rule changed, and the validator reports the same errors as in 0.7.13.

### Added

- **Line `brand-development`** in the GTM Factory (`gtm` 0.3.0): three Stages (`brand.platform.define`, `brand.identity.design`, `brand.approve`), the Skills `brand.platform` and `brand.identity` (group `gtm`), the Artifacts `brand-platform`, `brand-platform-draft` and `brand-profile-draft`, and the scenarios GTM-07 to GTM-09. The platform holds purpose, audience, insight, competitive frame, positioning, differentiator, benefits, proof, values, personality, voice principles, essence and a brief for the identity. Purpose and values are proposed and decided by the owner.
- `reference/use-cases/brand-research.md`: the research behind the contract, with how far each source was checked. Only the Golden Circle page was read. The rest came from search results and secondary summaries, and nothing was found for Wolff Olins.

### Changed

- `brand-profile` keeps its contract and now has a producer, `brand.approve`. Its owner is the GTM Factory, and the Web Factory consumes it.
- `gtm.md`, the graph, the reference table and the list of candidate use cases describe the brand as defined.

## 0.7.13

The Business Factory is created, and Core tests no longer name any Factory. No Core requirement or validation rule changed, and the validator reports the same errors as in 0.7.12.

### Added

- **Business Factory** (`business` 0.1.0), the root of the other Factories: the Lines `company-definition` and `company-revision`, four Stages, the Skills `business.modeling`, `assumption.mapping`, `capability.mapping` and `strategy.articulation` (foundation group), seven new Artifact contracts (`company-brief`, `company-draft`, `business-model`, `assumption-register`, `company-confirmation`, `company-baseline`, `company-evidence`), a use case document, a graph document and seven scenarios (BUSINESS-01 to BUSINESS-07). It starts from an incomplete description, records what is unknown as assumptions, and issues a definition only through the owner's decision.
- `reference/use-cases/business-research.md`: the research behind the contracts, with how far each source was checked. The Business Model Canvas page of Strategyzer and the schema.org Organization page were read. The rest came from search results and secondary sources, and the TOGAF page could not be read. No source was found for staffing or managed-service models.

- **Entry fields.** The contracts of the Business Factory that hold lists of entries declare the fields of each entry (`entry_fields`): `business-model`, `assumption-register`, `company-draft` and `company-confirmation`. `assumption-register` is restructured so that the lens, the importance and the evidence belong to each assumption. The convention is documented in `reference/artifacts/README.md`, and a test checks that the declaration is consistent. It is not a Core requirement and the validator does not read it.

### Changed

- **Contracts of the Business Factory.** `business-strategy` 2.0.0 keeps the ends and the means (objectives, diagnosis, guiding policy, coherent actions, constraints) and drops `target_market` and `differentiation`, which belong to the business model and to the positioning. `capability-profile` 2.0.0 drops `offerings`, because a capability is not an offer. The Business Factory owns both.
- **GTM Factory 0.2.0.** `positioning.define` 2.0.0 and `positioning-definition` 2.0.0 also take the `business-model`, because a position is how the value propositions are presented to the customer segments. Scenarios GTM-01, 02, 04, 05 and 06 take it as an input.
- **Core tests no longer name a Factory.** The purpose test checks that every purpose is a sentence long enough to state a value, and the scenario class test checks that a scenario that says it cannot be executed is not classed as representable. Adding a Factory no longer needs a change to the tests.
- `business-strategy` has an owner: the Factory that produces it. No Artifact is left without an owner.

### Decided, not yet defined

- The brand contract: an upstream `brand-platform` Artifact, with `brand-profile` unchanged. It is defined together with its Line, `brand-development`, in the next release and after a bounded research of brand frameworks. The shape of the Line is written in `reference/use-cases/gtm.md`.

## 0.7.12

The GTM Factory is created, Factories can be validated and versioned on their own, and the list of candidate use cases is revised. No Core requirement or validation rule changed, and the validator reports the same errors as in 0.7.11.

### Added

- **GTM Factory** (`gtm` 0.1.0): the Lines `market-intelligence` and `positioning-definition`, their four Stages, the Skill `positioning.definition` (now in `reference/skills/gtm/`), a use case document, a graph document and six scenarios (GTM-01 to GTM-06). Its outputs are `market-opportunity-report` and `positioning-statement`.
- **`--factory <id>`** in the validator: it validates one Factory with the Artifacts and Skills it uses, and `check.py` runs it for every Factory. A broken Factory no longer stops another one from validating.
- **`--consumers <artifact>`** in the validator: it prints the owner of an Artifact contract, its producers and its consumers.
- **Ownership of contracts** (`reference/README.md`): the owner of an Artifact is the Factory that produces it, or the only Factory that consumes it when nothing produces it. `business-strategy`, consumed by two Factories and produced by none, is undecided until the Business Factory exists.
- `reference/use-cases/gtm-stage-0.md`: the analysis behind the two decisions taken for the GTM Factory.

### Changed

- **Versions.** `VERSION` is now the version of Core: the specification and the conformance framework. A Factory has its own version in its `factory.yaml`. A change inside `reference/` changes the version of the definitions it touches and is not a release of Core. Factories are used from `main`. The rules are in `CONTRIBUTING.md`.
- **Web Factory 2.0.0.** It no longer has the Lines `market-intelligence` and `positioning-definition`, and it no longer outputs the two Artifacts. It takes `positioning-statement` and `market-opportunity-report` as inputs, as its Lines already declared. It has 7 Lines. Scenarios WEB-01 and WEB-02 start from the approved position as an input.
- **Scenario tests are generic.** `conformance/tests/use_cases/test_scenarios.py` replaces the test of the Web Factory and covers every Factory, including a scenario that crosses from one Factory to another by Artifact id. A use case no longer needs its own scenario test.
- **Candidates.** The Business Factory is added as the planned root Factory, defined after the commercial domain model. Sales is added, to be decided as a Factory of its own or as part of GTM. Marketing and Knowledge are not candidates: they are part of the GTM Factory and of the Web Factory.
- The validation report no longer repeats the metrics of each Factory, which are in its use case document.

### Decided, not yet defined

- The brand contract is evolved with an upstream `brand-platform` Artifact, and `brand-profile` stays as it is. The new Artifact is defined together with the Line that produces it, because an Artifact that no Stage uses is rejected.
- The Business Factory is a separate root Factory, with a boundary of facts about the company (Business) and the way it goes to market (GTM).

## 0.7.11

The Core Specification now contains only requirements for people who define a factory or build an engine. No schema, Factory or validator rule changed, and the validator reports the same errors as in 0.7.10.

### Changed

- **Validation levels** moved from the specification to `conformance/validation-levels.md`, together with how results are reported.
- **Requirement traceability** moved from Annex A of the specification to `conformance/traceability.md`. The specification no longer names tests, and the table of validation rules lost its "Verified by" column. A test checks that every requirement is traced once and that every test named there exists.
- **Versioning and releases** moved from the specification to `CONTRIBUTING.md` (section Versions and releases), because they describe how this repository is published and not what a factory definition or an engine must do. The validator still rejects a repository whose version disagrees across files.
- **Deferred features** are removed from the specification. The cardinality draft was already in `spec/models.md`, under Open questions.
- **Tool and repository details** left the specification: the validator options (`--graph`, `--root`) and the format of its graph output are in `conformance/README.md`, and the remark that Skills in this repository are instructions is gone.
- **Requirements.** Retired and never reused: VER-001 to VER-004 (repository versioning), CONF-004 (reporting by validation level, now a rule of the conformance framework) and BIZ-002 (a documentation rule, covered by `spec/business-output.md`). The specification has 51 requirements instead of 57, and about 290 lines instead of 386.

## 0.7.10

No schema, Factory or validator rule changed, and the validator reports the same errors as in 0.7.9. The README is rewritten for people who define a Factory, build an engine or contribute to the specification, and use cases are separated from the specification.

### Changed

- **README.** It says what AI Factory Core is, who it is for, shows a four-step example, the layout, the check command and the documentation map. It has about 100 lines instead of 447. Its reference content moved: the Run lifecycle diagrams and the operation cycle to `spec/operations.md`, the composition patterns, the lifecycle diagram and the principles to `spec/models.md`, and the meaning of the execution modes to the Stage section of the specification.
- **Vocabulary.** A factory definition is what an implementer writes, and the Core Specification is the document. The terms "AI Factory Definition" and "Factory Specification" are no longer used. The Terms table of the specification has six rows.
- **Use cases are separate from the specification.** The Reference Factory conformance class and the requirements UC-001 to UC-005 and CONF-002 are removed from the specification, and their identifiers are retired and never reused. Their rules are now in `reference/use-cases/README.md`, the use case table is in `reference/README.md`, and the root README only links to it. The specification sections are renumbered: versioning is section 9 and deferred features section 10. The specification has 57 requirements instead of 62.
- **Requirements.** The README invariants are removed. Each one was already covered by a requirement, and three gaps are closed: DEF-005 (an Artifact type can be reused), OPS-009 (a consumer also checks freshness and permissions) and VER-003 (a release is made only when the validation passes).
- **Repeated rules.** Rewordings of requirements in `stage-contract.md`, `observability.md`, `models.md` and `CONTRIBUTING.md` now link to the specification, and a test rejects them.

### Removed

- The README sections Run, Factory, Line, Stage, Skill, Artifact, Composition, Lifecycle, Factory operation cycle, Semantic evaluation capabilities, Principles, Factory Specification invariants and Adoption strategy. Everything they held is in the specification, `models.md` or `operations.md`, except the adoption roadmap, which is dropped.
- The "Factory invariants" metric of the validation report.

## 0.7.9

A requirement and a directory were removed. No schema, Factory or validator rule changed, and the validator reports the same errors as in 0.7.8. The specification stays open: it is a working specification.

### Removed

- The `evolution/` directory and everything in it: the gap register, the architecture decisions, the proposal for 0.8.0, the GTM evaluation and the assessment of 0.7.4. They stay in git history and in the tags up to `v0.7.8`. The repository has three areas: `spec/`, `conformance/` and `reference/`.
- Requirement UC-006, which required gaps to be recorded in a register. The specification has 62 requirements instead of 63.
- The `gaps` field of the Web Factory scenario files, the Gaps column of the scenario table, and the tests of the register.

### Changed

- VER-004: while the major version is 0, any change MAY be a patch version, as in SemVer for 0.y.z. From 1.0.0 a change to a requirement is a minor or major version.
- The validation report is generated output of the conformance framework, so it moved to `conformance/validation-report.md`.
- The specification section on evolution is now "Deferred features". Documents that linked the removed files no longer do. The GTM candidate keeps a short summary of its two open questions in `reference/use-cases/candidates.md`.

## 0.7.8

No Factory, schema or validator rule changed. The validator behaves and reports errors exactly as in 0.7.7.

### Changed

Four validation rules restated a requirement that already had an identifier. They now carry the original identifier, and the four duplicated identifiers are retired and never reused. The other validation identifiers are not renumbered. The specification has 63 requirements instead of 67.

| Before | Now | Rule |
| --- | --- | --- |
| VAL-011 | DEF-042 | Stage and Skill ids never collide. |
| VAL-012 | DEF-014 | `deterministic` with an executor requires `logic`. |
| VAL-017 | DEF-002 and DEF-003 | Ids are unique and match their pattern. Versions are semantic. |
| VAL-018 | VER-002 | The version agrees across files. |

### Added

- GAP-016 (Operations requirements have no conformance suite) and GAP-017 (one version couples the specification and the Reference Factories) in the gap register, both candidates.
- ADR-015: a validation rule that restates a requirement keeps its identifier.
- A note in the proposal for 0.8.0: a suite for GAP-016, and GAP-017 reopened only after a first engine runs it.

## 0.7.7

The repository is named AI Factory Core and its specification is structured as a formal specification. No Factory, schema or validator rule changed, and the repository keeps one version.

### Changed

- **Name.** README, specification and models document are titled AI Factory Core. Core, AI Factory, Reference Factory and Engine are defined in the specification.
- **Layout.** The repository has four areas, one directory each: `spec/` (the specification), `conformance/` (tools and tests), `reference/` (Reference Factories and use cases) and `evolution/` (evidence, decisions, proposals). Moves keep git history. Where things went:

| Before | Now |
| --- | --- |
| `docs/specification.md`, `docs/core-domain.md` | `spec/specification.md`, `spec/models.md` |
| `docs/operations.md`, `docs/stage-contract.md`, `docs/observability.md`, `docs/business-output.md`, `docs/references.md` | `spec/` with the same names |
| `schemas/` | `spec/schemas/` |
| `factories/`, `skills/`, `artifacts/` | `reference/factories/`, `reference/skills/`, `reference/artifacts/` |
| `docs/use-cases/` | `reference/use-cases/` |
| `docs/architecture/` | `evolution/` |
| `scripts/`, `tests/` | `conformance/`, `conformance/tests/` |

- **Specification structure.** `spec/specification.md` has an abstract, conventions with requirement language, terms, conformance classes (definition set, Reference Factory, engine), the Definition model, the validation rules, Operations requirements, Business Output rules, use case rules, versioning and an evolution section. Every requirement has an identifier, and Annex A says how each is verified.
- The validator and the report script read the new layout. The fixture is nested under `reference/` so that it mirrors the real layout.

### Added

- Requirement identifiers (`DEF`, `VAL`, `OPS`, `BIZ`, `UC`, `VER`, `CONF`) and a traceability test: every requirement is defined once, indexed once, and names a test that exists, or `implementation`, or `review`.
- Tests for a duplicate id, an id that breaks its pattern, an invalid version, a Line that receives and produces one Artifact type, a Skill that declares Artifacts or acceptance, an Artifact without a contract, and that the examples in the Operations contract follow their schemas.
- A `README.md` in each new top-level directory.
- `evolution/evaluation-gtm-factory.md`: an evaluation of a Go-to-Market Factory as a candidate use case. It adds no definition. GTM becomes the first candidate in `reference/use-cases/candidates.md`.

## 0.7.6

Consolidation of the architectural boundaries before 0.8.0. No schema, definition, Factory or conformance rule changed.

### Added

- `docs/business-output.md`: the Factory Business Output Model, an explanatory reference. It adds no entity, field or rule.
- Three architectural models with explicit responsibilities (Factory Definition, Factory Operations, Factory Business Output), four areas of the repository, and a documentation map with one authoritative document per rule. See the README and `docs/core-domain.md`.
- `scripts/report_validation.py`, which generates architecture metrics, use case metrics, tests by validation level and executed results from the definitions and the tests, and writes them into generated blocks of the documents.
- `tests/test_documentation.py`: the metrics in the documents equal the computed ones, every rule has one source, and validation levels are named the same everywhere.
- A `scope` field in every gap record (Factory Definition, Factory Operations, Factory Business Output, Conformance Framework, Reference Use Case, Runtime Implementation, Documentation).
- A contract versus implementation section in `docs/operations.md`.
- A Validation status section and a metrics block in the Web Factory document. Its numbers are labelled as use case metrics.

- `scripts/check.py`: one command that validates the definitions, runs every test and prints the results by validation level. CI runs it.
- A `README.md` in every top-level directory, a use case template (`docs/use-cases/TEMPLATE.md`) and task playbooks in `CONTRIBUTING.md`.
- Tests that a Factory is a complete use case (document, graph, scenarios, scenario test, README row, template sections), that every link and anchor resolves, that the layout is documented, and that no stray directory appears.

### Changed

- The README opens with what AI Factory is, the repository layout and the commands, before the architecture detail.
- Validation levels are named Specification conformance, Factory conformance, Scenario representability, Runtime integration and Business outcome evaluation in every document.
- The use case standard has eleven sections grouped by model, and states that a use case never redefines a universal rule.
- Rules that were restated in several documents (Stage versioning, the Line receive and produce rule, the Stage and Skill test, validator checks, validation levels) now live in the specification and are linked elsewhere.
- The gap register, decisions and the proposal for 0.8.0 are organized by affected scope.
- The validation report is generated for its metrics and test results and reports architecture and use case metrics apart.

## 0.7.5

Preparation for 0.8.0: use cases validate the specification and expose its limits. The definition format is unchanged.

### Added

- Web Factory, the first reference use case: nine Lines, 42 Stages, 15 Skills and 50 Artifact contracts, built from the business value of a company's digital presence.
- Use case standard (`docs/use-cases/README.md`), the Web Factory document, 22 scenarios, a graph document that a test keeps equal to the validator output, and candidate use cases.
- `docs/architecture/`: assessment of 0.7.4, gap register (15 gaps), architecture decisions, validation report and a proposal for 0.8.0.
- Tests for Factory conformance (`tests/test_factories.py`) and scenario representability (`tests/use_cases/`).
- Validator rules: a Line must be listed by its Factory, a Stage or Line must be inside a Factory directory, and a Skill or Artifact must be used by a Stage.

### Changed

- Specification section 10 describes use cases and the five kinds of validation. Conformance includes every real Factory.
- The test helper that copies the repository leaves out real definitions, so fixture tests stay isolated.
- README and layout describe the use cases.

## 0.7.4

The repository is now the specification alone. The definition format is unchanged.

### Removed

- The Media Factory and the Web Factory, with their Lines, Stages, Skills and Artifacts, and `docs/use-cases/`. They stay in git history and in the tags up to `v0.7.3`. Reference use cases and examples return in 0.8.0.

### Changed

- `docs/specification.md` is a clean normative document, with examples that equal the conformance fixture.
- Tests run on `tests/fixtures/example/`, a minimal Factory, instead of a real Factory. A repository with no Factory is valid.
- The validator accepts `--root <path>`, reads schemas from its own repository, and checks versions only when a `README.md` exists.
- README and docs use neutral examples instead of Media Factory ids.

## 0.7.3

The repository has one version. No definition, schema or rule changed.

### Added

- `VERSION` file. The validator checks that `VERSION`, `README.md`, `CHANGELOG.md` and `docs/specification.md` agree.
- Tests that compare the graph and the Stage table in the specification with the definitions.
- Release procedure in `CONTRIBUTING.md` and the specification (§17).

### Changed

- `docs/specs/v0.7.1.md` is now `docs/specification.md`. It has no version in its name and describes the current version.

## 0.7.2

Documentation only. The definition format stays [v0.7.1](spec/specification.md); no schema, validator, Stage, Skill or Artifact changed.

### Changed

- `docs/specification.md` is a normative document: implementer instructions, baseline notes and the work order are removed.
- `docs/observability.md`: fixed a broken anchor, and marked the metrics that depend on proposed fields (`fallback`, `verification`) as proposed.
- `README.md`: removed the composite package mention and a stray name.

### Removed

- `docs/evaluations/factory-composition-evaluation.md`, a temporary proposal that overlapped the Web Factory use case.

## 0.7.1

0.7.0 was never released. This entry covers all changes since 0.6.0. The specification is [docs/specification.md](spec/specification.md).

### Added

- Media Factory production design: production profile, video blueprint, asset review gate, quality evaluation, deliverables package.
- `--graph` option in the validator, which prints the graph inferred from Artifacts.
- Validator rules: single provider per input, unconsumed Line inputs, unproduced Factory outputs, unused Stage files, Stage and Skill id collisions.
- `execution.executor` (`logic`, `agent`, `human`).
- Web Factory use case: `website-production`, `website-maintenance` and `website-audit` Lines, with documentation in `docs/use-cases/website.md`.
- OpenTelemetry mapping in `docs/observability.md`.

### Changed

- `inputs`/`outputs` renamed to `input_artifacts`/`output_artifacts` in Stages and Lines.
- The production graph is inferred from Artifacts.
- Acceptance is a mapping of criterion id to one sentence.
- `skills` and `input_artifacts` are optional in Stages.
- Seven Skills renamed: `narrative.design` to `story.structure`, `image.generate` to `image.sourcing`, `video.compose` to `scene.sequencing`, `video.render` to `media.encoding`, `thumbnail.generate` to `keyframe.selection`, `subtitles.generate` to `caption.timing`, `quality.evaluate` to `quality.assessment`.
- The attempt record is named Attempt, not Trace. Trace means an OpenTelemetry trace.
- Evidence wording: Artifact when a Stage produces it, Operations record otherwise.
- Stage contract draft: `model`, `fallback`, `verification` and structured `when` are marked as proposed.
- Media Factory 0.2.0, all Stages 1.1.0.

### Removed

- `depends_on` and `when` from Stages.
- Six Stages: `narrative.design`, `storyboard.design`, `assets.generate`, `motion.generate`, `audio.generate`, `video.compose`.
- Six Artifacts: `storyboard`, `image`, `motion-specification`, `video-clip`, `voice-audio`, `media-assets`.
- Four Skills: `asset.review`, `deliverables.package`, `motion.image`, `voice.generate`.
- `newsletter` from the Media Factory outputs.
- The composite Artifact example.
