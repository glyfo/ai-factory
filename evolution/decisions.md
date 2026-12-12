# Architecture decisions

Status: evidence of architecture evolution, not normative.

Each decision states the problem, the options tried in the order the [use case standard](../reference/use-cases/README.md#gaps-and-decisions) requires, what was chosen and what was rejected. None adds an entity or a field to the definition format.

## ADR-001: Nine Lines instead of six

Problem: the brief lists six candidate Lines for the Web Factory and asks to separate or consolidate them as production requires.

Chosen: nine Lines (see [web.md](../reference/use-cases/web.md#5-factory-composition)). Three were added, `positioning-definition`, `presence-assessment` and `presence-publication`, each justified by a scenario. None was removed.

Rejected: keeping six. Positioning and publication would have lived inside `presence-development`, which then could not be reused for WEB-02, WEB-18 and WEB-19.

## ADR-002: Assessment is its own Line

Problem: WEB-13 needs an assessment that ends with nothing to do. Stages always run and there is no conditional execution.

Tried: a conditional Stage (not in the specification), an empty change plan (the change Line would still build and publish), a separate Line.

Chosen: `presence-assessment` delivers proposals that can be empty. Operations creates a `presence-evolution` Run only when there are proposals ([GAP-005](gap-register.md#gap-005)).

Rejected: adding `when` to Stages. One use case does not justify it, and the separate Line already works.

## ADR-003: Positioning is its own Line

Problem: a change of position (WEB-02) must not rebuild the presence from scratch.

Chosen: `positioning-definition` delivers an approved `positioning-statement`. `presence-development` consumes it, and `presence-evolution` receives it inside `change-material`.

## ADR-004: Publication is its own Line

Problem: a failed publication (WEB-18) and a recovery (WEB-19) must not repeat production.

Chosen: `presence-publication` consumes a `release-candidate` and is the only Line that touches the outside. Production Lines end at a verified candidate.

Rejected: publishing inside `presence-development` and `presence-evolution`. That would duplicate the publication Stages and make recovery a full rebuild.

## ADR-005: Authority is not a Line

Problem: the brief asks whether authority development is a Line or a distributed objective.

Chosen: distributed. Authority is observed from outside, and no Artifact can be declared achieved by production. Four Lines contribute (knowledge, evidence, claims, discoverability), and `presence-assessment` lists the gaps.

Rejected: an `authority-development` Line. Its only output would be an assertion the Factory cannot verify.

## ADR-006: Baseline and release are different contracts

Problem: a change starts from the published site and produces a new published site, and a Line cannot receive and produce one Artifact type.

Chosen: `presence-release` records what was published. `presence-baseline` is the starting point of a Run, with the inventory and the capture time, and Operations materializes it from the latest release ([GAP-004](gap-register.md#gap-004)).

Rejected: renaming the same contract. The two differ in meaning, in required fields and in who produces them.

## ADR-007: A composite `change-material` instead of optional inputs

Problem: a change may need updated facts, a knowledge asset, an evidence asset or a position, depending on the request ([GAP-001](gap-register.md#gap-001)).

Chosen as a workaround: one composite Artifact that Operations assembles, with each item referenced by identity.

Not chosen as a solution: it hides the type and provenance of each item. The gap stays Confirmed and goes to the 0.8.0 proposal.

## ADR-008: The validator also rejects unused and unlisted definitions

Problem: three conformance defects let invalid repositories pass (see the [assessment](assessment-0.7.4.md)).

Chosen: three rules. They detect only mistakes, so they remove no capability.

Rejected: leaving it to review. The 0.7.0 baseline had six unused Artifacts that review missed.

## ADR-009: Triggers and schedules stay in Operations

Problem: the Factory is activated by events, schedules and requests.

Chosen: Lines stay finite. The trigger table is documentation in the use case ([GAP-010](gap-register.md#gap-010)).

Rejected: an event and schedule language in the definition ([GAP-015](gap-register.md#gap-015)). Every trigger the Web Factory needs is handled by choosing which Line to activate.

## ADR-010: Gap records are single-line YAML

The brief proposes a record with block scalars. The repository YAML subset has none, so a test could not parse it. The record keeps the same fields with single-line values.

## ADR-011: Three models and four areas

Problem: the repository used "Factory Operations" for a lifecycle responsibility, a contract and an implementation, and the use case numbers could be read as the size of the architecture.

Tried: a new `business` entity or field (rejected, because results are Artifacts and the Web Factory needed neither), a fourth model for the conformance framework (rejected, because it verifies the models and does not define production), keeping two concerns (rejected, because business acceptance and outcomes were documented but had no reference).

Chosen: three models, Factory Definition, Factory Operations and Factory Business Output, with the lifecycle responsibilities kept apart from them, and four repository areas that group documents and tools without adding a model. The Business Output Model is explanatory and adds no entity, field or schema. See [models.md](../spec/models.md#architectural-models).

## ADR-012: One authoritative document per rule

Problem: the same rule was written in several documents (Stage versioning in three, the Line receive and produce rule in three, the Stage and Skill test in two, the validation levels in three). Copies drift.

Chosen: the specification owns normative rules and other documents link to it. The README holds a documentation map, and a test checks that the key rule sentences appear in one document only.

Rejected: generating all copies. It would hide the question of which document is authoritative.

## ADR-013: Metrics are generated and checked

Problem: counts such as the number of Lines or tests were written by hand in several places, and the use case counts could be read as architecture counts.

Chosen: `conformance/report_validation.py` computes architecture metrics, use case metrics, tests by validation level and executed results. Generated blocks hold them, and a test fails when a block or a count in the text drifts. Architecture and use case metrics are reported in separate tables.

Rejected: a new schema or a metrics file in the definition. The numbers are derived and do not belong in definitions.

## ADR-014: A formal specification in a layout of four areas, with one version

Problem: the repository mixed the specification, its tools, the reference Factories and the evidence at the same level, and the specification was a document without identifiable requirements or conformance classes. Someone adopting AI Factory Core could not tell what to implement, what to reuse and what was only an example.

Chosen: four directories, one per area (`spec/`, `conformance/`, `reference/`, `evolution/`), and a specification with terms, conformance classes, requirement identifiers and an index that says how each requirement is verified. Moves keep git history, and the changelog lists where each file went.

Rejected: a separate version for the specification and for the repository. It would show that a change to a use case is not a change to the specification, but it asks every reader to track two numbers, and the 0.7.3 release removed exactly that confusion. The repository keeps one version, which the specification requires (VER-001).

Rejected: moving the reference Factories to their own repositories now. One reference Factory exists, and the evidence for Core still comes from using it next to the specification. The question is open for when the next ones mature.

## ADR-015: A validation rule that restates a requirement keeps its identifier

Problem: four validation identifiers duplicated requirements that already had one: VAL-011 restated DEF-042, VAL-012 restated DEF-014, VAL-017 restated DEF-002 and DEF-003, and VAL-018 restated VER-002. A rule with two identifiers breaks the principle of ADR-012.

Chosen: the rows of the validation rules table carry the original identifier, and the Annex A rows of the duplicates are removed. VAL-011, VAL-012, VAL-017 and VAL-018 are retired and are never reused. The remaining VAL identifiers are not renumbered. The retired identifiers appear only here and in the changelog, so that the specification does not have to index them.

Rejected: renumbering the VAL rules, which breaks references in the history, and keeping the duplicates, which leaves two identifiers for one rule.

