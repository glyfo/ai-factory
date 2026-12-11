# Architecture decisions

Each decision states the problem, the options tried in the order the [use case standard](../use-cases/README.md#gaps-and-decisions) requires, what was chosen and what was rejected. None adds an entity or a field to the definition format.

## ADR-001: Nine Lines instead of six

Problem: the brief lists six candidate Lines for the Web Factory and asks to separate or consolidate them as production requires.

Chosen: nine Lines (see [web.md](../use-cases/web.md#5-factory-composition)). Three were added, `positioning-definition`, `presence-assessment` and `presence-publication`, each justified by a scenario. None was removed.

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
