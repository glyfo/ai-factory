# AI Factory Specification

Version: 0.7.3

Repository: `glyfo/ai-factory`. This is the only specification file. It always describes the version in `VERSION`.

This is the normative description of the definition format. The format was introduced in 0.7.1 and has not changed since. `CHANGELOG.md` lists the changes between versions. Version 0.7.0 was never released. Sections 5, 6, 12 and 14 also record the migration from 0.6.0.

## 0. Conventions

1. Definitions stay inside the YAML subset the validator parses: mappings, string scalars, lists of strings. No lists of mappings, inline collections, block scalars or inline comments. An empty list cannot be written, so omit the field instead. A string value must not start and end with a double quote.
2. The repository stays dependency-free.
3. Documentation is written in English, in the repository's existing style, without em dashes.
4. `python3 scripts/validate_definitions.py` and `python3 -m unittest discover -s tests -v` must pass.

## 1. Origin

The changes are relative to 0.6.0 (commit `42a1564`). Git history keeps that baseline, including the six Stages, six Artifacts and four Skills that §5 and §6 remove.

## 2. Summary of changes

| # | Change |
| --- | --- |
| 1 | Rename `inputs`/`outputs` to `input_artifacts`/`output_artifacts` in Stages and Lines. |
| 2 | Remove `depends_on` and `when` from Stages. The graph is inferred from the Artifacts. |
| 3 | Acceptance becomes a mapping of criterion id to a plain-language sentence. |
| 4 | Separate Stages from Skills: renames, four deletions, a collision rule. |
| 5 | Remove definitions that no Line uses, and the unproduced Factory output. |
| 6 | Adopt `execution.executor`. Mark the rest of the Stage contract draft as proposed. |
| 7 | Rename the attempt record from "Trace" to "Attempt" and add the OpenTelemetry mapping. |
| 8 | Fix the Evidence wording. |
| 9 | Make `skills` and `input_artifacts` optional in the Stage schema. |
| 10 | Keep the repository a reference specification, and add the Web Factory use case (§16). |

Deferred, not in this version: cardinality (`[]` collections and per-element repetition). See §11.

## 3. Stage

One file per Stage: `factories/<factory>/stages/<stage-id>.yaml`.

```yaml
id: assets.review
version: 1.1.0
objective: Record operator approval of the assets selected for video composition.

input_artifacts:
  - asset-set

output_artifacts:
  - approved-asset-set

execution:
  mode: guided
  executor: human

acceptance:
  asset-review-recorded: The decision on every asset is recorded with the reviewing role.
```

| Field | Required | Meaning |
| --- | --- | --- |
| `id` | yes | Production step name. |
| `version` | yes | Semver. |
| `objective` | yes | The transformation, in one sentence. |
| `input_artifacts` | no | Artifact ids consumed. Omit when none. |
| `output_artifacts` | yes | Artifact ids produced. At least one. |
| `skills` | no | Skill ids the Stage uses. Omit when none. |
| `execution.mode` | yes | `exploratory`, `adaptive`, `guided` or `deterministic`. |
| `execution.executor` | no | `logic`, `agent` or `human`. |
| `acceptance` | yes | Mapping of criterion id to one sentence. At least one entry. |

Removed: `inputs`, `outputs`, `depends_on`, `when`.

Rules:

- Criterion ids match `^[a-z][a-z0-9-]*$` and are unique within the Stage. The id is what Operations records. The sentence is what a person, model or script evaluates. A sentence is one line and starts with a capital letter.
- Every output is always validated against its Artifact contract. Do not write that as a criterion. Remove `schema-valid` everywhere, including `README.md` and `docs/stage-contract.md`.
- **Contract:** `objective`, `input_artifacts`, `output_artifacts`, `acceptance`. **Guidance:** `skills`, `execution`.
- **Versioning:** a contract change that can break a consumer or reject a previously accepted result is major. A guidance change, or a new criterion that previously accepted results still pass, is minor. Wording only is patch. Changes to the definition file format are covered by the specification version, not by definition versions.
- `execution.executor: human` marks a human gate, as described in `docs/stage-contract.md`.
- If `execution.mode` is `deterministic` and `executor` is set, `executor` must be `logic`.

Schema changes in `schemas/stage.schema.json`:

- `required`: `id`, `version`, `objective`, `output_artifacts`, `execution`, `acceptance`.
- Properties: `input_artifacts`, `output_artifacts` (arrays of strings), `execution.executor` (enum), `acceptance` (object, `minProperties: 1`, `propertyNames` with the id pattern, `additionalProperties` a string schema with `minLength: 1`).
- Remove `inputs`, `outputs`, `depends_on`, `when`. `additionalProperties` stays `false`.

## 4. Line

One file per Line: `factories/<factory>/lines/<line-id>.yaml`.

```yaml
id: newsletter-to-video
version: 1.0.0

input_artifacts:
  - newsletter
  - brand-profile
  - production-profile

output_artifacts:
  - video
  - thumbnail
  - subtitles
  - video-package

stages:
  - content.extract
  - video.blueprint.design
  - assets.produce
  - assets.review
  - timeline.compose
  - quality.evaluate
  - video.render
  - thumbnail.generate
  - subtitles.generate
  - deliverables.package
```

`schemas/line.schema.json` renames `inputs`/`outputs` to `input_artifacts`/`output_artifacts` and keeps them required.

The Line declares what it receives, what it delivers and which Stages take part. It declares no edges.

A Stage runs after the Stage that produces each of its input Artifacts. If a Stage must run after another without consuming anything from it, an Artifact is missing. The current Line already follows this: `video.render` consumes `quality-report`, so rendering cannot start before quality evaluation.

`python3 scripts/validate_definitions.py --graph` prints the inferred graph of every Line. Expected output for the current Line:

```text
newsletter-to-video 1.0.0
  content.extract         <- newsletter
  video.blueprint.design  <- content.extract, brand-profile, production-profile
  assets.produce          <- video.blueprint.design, brand-profile
  assets.review           <- assets.produce
  timeline.compose        <- video.blueprint.design, assets.review
  quality.evaluate        <- video.blueprint.design, assets.review, timeline.compose
  video.render            <- timeline.compose, quality.evaluate
  thumbnail.generate      <- video.render, brand-profile
  subtitles.generate      <- video.blueprint.design, video.render
  deliverables.package    <- quality.evaluate, video.render, thumbnail.generate, subtitles.generate
```

Each line lists the providers of the Stage's inputs, without repeats: Stages first, in Line order, then Line inputs. Stage names are padded to the longest Stage name plus two spaces. If the validation has errors, `--graph` prints them and exits with status 1 without printing a graph. Without `--graph` the script behaves as today.

## 5. Stage and Skill

| | Stage | Skill |
| --- | --- | --- |
| Answers | **What** transformation happens and what is accepted. | **How** to do a kind of work well. |
| Owns | Objective, Artifacts in and out, acceptance. | Instructions, knowledge, examples, code. |
| Knows | The Artifacts it consumes and produces. | A technique. Never which Line, Stage or Artifact uses it. |
| Named as | A production step: `video.render`. | A capability: `media.encoding`. |

Test: *if it is replaced, does the accepted output of the Line change?* Yes: Stage. No: Skill.

A Skill never declares Artifacts or acceptance. A Skill that only restates a Stage objective is not a Skill: delete it, and let its Stage list no Skill or a real capability.

### Renames

For each: move the directory within its group, update `id`, bump the minor version, rewrite `description` and `SKILL.md` to describe the technique without restating a Stage objective or naming a Line, Stage or Artifact. Keep every substantive instruction. Update every Stage that references it.

| Current Skill | New Skill | Capability |
| --- | --- | --- |
| `skills/foundation/narrative.design` | `skills/foundation/story.structure` | Structure content into beats with a beginning, development and close, each mapped to a source point. |
| `skills/media/image.generate` | `skills/media/image.sourcing` | Generate or select images and record their source and rights. |
| `skills/media/video.compose` | `skills/media/scene.sequencing` | Order visual assets on a timeline by scene, with durations and transitions, and report gaps. |
| `skills/media/video.render` | `skills/media/media.encoding` | Encode media to a declared delivery format and verify the file properties. |
| `skills/media/thumbnail.generate` | `skills/media/keyframe.selection` | Choose or produce one representative still from a video. |
| `skills/media/subtitles.generate` | `skills/media/caption.timing` | Produce timed text cues that match the spoken or written narrative. |
| `skills/media/quality.evaluate` | `skills/media/quality.assessment` | Produce quality evidence with deterministic checks, semantic judgment and human review. |

`scene.sequencing` comes from the current `video.compose` Skill. Remove the audio instructions (no live Stage handles audio) and replace "storyboard scene" with "scene". In `visual.storytelling/SKILL.md`, replace "in the storyboard" with "in the scene notes". After this section, no `SKILL.md` or `skill.yaml` names a deleted Artifact, Stage or Skill.

### Deletions

| Skill | Reason |
| --- | --- |
| `asset.review` | One sentence that restates the `assets.review` objective. Its content becomes the Stage's acceptance. |
| `deliverables.package` | One sentence that restates the `deliverables.package` objective. |
| `motion.image` | Used only by a deleted Stage. |
| `voice.generate` | Used only by a deleted Stage. |

Unchanged: `text.extract`, `visual.storytelling`, `brand.composition`.

## 6. Cleanup (migration from 0.6.0)

- Delete the six orphan Stages: `narrative.design`, `storyboard.design`, `assets.generate`, `motion.generate`, `audio.generate`, `video.compose`.
- Delete the six unused Artifacts: `storyboard`, `image`, `motion-specification`, `video-clip`, `voice-audio`, `media-assets`.
- `factories/media/factory.yaml`: remove `newsletter` from `outputs`. Bump the Factory to `0.2.0`.
- `README.md`: remove examples that use deleted Stages, Artifacts or Skills, and the composite Artifact example (`components`), which the schema does not support. Update the "Reference production Line" diagram to the live Line.

Git history keeps everything deleted here.

## 7. Stage contract draft

In `docs/stage-contract.md`:

- Mark `execution.executor` as adopted in 0.7.1 (§3).
- Mark `model`, `fallback`, `verification` and the structured `when` as **Proposed, not in the schema**. Keep their text. Move them under one heading "Proposed extensions".
- Update every example to the field names in this document and the acceptance mapping. With the mapping, `verification` (when adopted) can key on criterion ids. Remove `schema-valid` from the examples.
- Rename "Trace" to "Attempt" (§8).
- Keep validation rule 4 (`deterministic` requires `logic`). Mark rules 1, 2, 3 and 5 as belonging to the proposed extensions.
- Replace the Versioning table with the rule in §3, and keep the sentence that links to "Contracts and versions".
- Remove the open point about `when` being free text and the open point listing pending schema changes for `executor`. Keep the pending list for `model`, `fallback`, `verification` and structured `when`.
- In "Maturity" and "Human gate", mark the sentences that rely on `fallback` as proposed.

In `docs/core-domain.md`, Composition: replace the `depends_on`/`when` paragraph with: "A Line lists its Stages. The production graph follows from the Artifacts each Stage consumes and produces. The validator rejects inputs with no provider or more than one, and cycles."

## 8. Observability

In `docs/observability.md` and `docs/stage-contract.md`, rename the record of one attempt from **Trace** to **Attempt**. "Executor entries" keep their name. "Trace" is reserved for the OpenTelemetry meaning: the record of a whole Run.

Replace the "Export" section of `docs/observability.md` with:

> Records map to OpenTelemetry traces. The definition never references tracing; it contributes only ids and versions.

| AI Factory record | OpenTelemetry |
| --- | --- |
| Run | Trace, root span `run <line-id>` |
| Stage execution | Span `stage <stage-id>` |
| Attempt | Child span `attempt <n>` |
| Executor entry | Span event `executor.entry` |
| Skill use | Span `execute_tool <skill-id>` |
| Model and tool calls | GenAI semantic conventions (`gen_ai.*`), pinned version |
| Artifact instance produced | Span event `artifact.produced` |
| Artifact instance consumed | Span link to the producing span |
| Acceptance verdict | Span event `acceptance.verdict` |

| Attribute | On |
| --- | --- |
| `aif.factory.id`, `aif.factory.version`, `aif.line.id`, `aif.line.version`, `aif.run.id` | Run |
| `aif.stage.id`, `aif.stage.version` | Stage execution |
| `aif.attempt` | Attempt |
| `aif.executor`, `aif.executor.result`, `aif.executor.confidence` | `executor.entry` |
| `aif.artifact.id`, `aif.artifact.type`, `aif.artifact.digest` | `artifact.produced` |
| `aif.criterion.id`, `aif.criterion.passed` | `acceptance.verdict` |
| `aif.criterion.source` | `acceptance.verdict`, only when `verification` is adopted |

> The OpenTelemetry GenAI semantic conventions are in Development status. A runtime records the version it emits.

## 9. Evidence

Replace "Evidence is an Artifact" in `docs/core-domain.md` and `docs/operations.md` with:

> Evidence a Stage produces is an Artifact, for example `quality-report`. Evidence Operations records, such as cost, attempt results and feedback, is an Operations record, like a Run.

Update the Boundaries table row `Evidence` to: "Artifact when a Stage produces it; Operations record otherwise."

## 10. Validator

| Rule | Error |
| --- | --- |
| Stage and Line schemas use `input_artifacts`/`output_artifacts`. `inputs`, `outputs`, `depends_on`, `when` are rejected. | existing `unsupported field` message |
| Every Artifact, Skill and Stage reference resolves. | existing messages |
| Each Stage input has a provider in its Line: a Line input or a Stage of the Line. | `Line '<id>': Stage '<stage>' input Artifact '<artifact>' has no Line input or upstream producer` (existing message) |
| Each Stage input has exactly one provider. | `Line '<id>': Stage '<stage>' input Artifact '<artifact>' has more than one provider` |
| The inferred graph is acyclic. | `Line '<id>': Stage dependencies contain a cycle` |
| Every Line input is consumed by a Stage of the Line. | `Line '<id>': input '<artifact>' is not consumed` |
| Every Line output is produced by a Stage of the Line. | existing message |
| Every Factory output is produced by one of its Lines. | `Factory '<id>': no Line produces output '<artifact>'` |
| Every Stage file is used by a Line of its Factory. | `Stage '<id>': not used by any Line` |
| Stage and Skill ids never collide. | `Skill '<id>': id collides with Stage '<id>'` |
| `acceptance` is a non-empty mapping; ids match the pattern; values are non-empty. | schema error |
| `execution.executor` is `logic`, `agent` or `human`. | schema enum error |
| `deterministic` with an executor requires `logic`. | `Stage '<id>': deterministic mode requires executor 'logic'` |

Implementation notes:

- `validate_value` supports `additionalProperties` given as a schema object, `minProperties` and `propertyNames` (a schema with `pattern`, applied to each key).
- Replace `has_cycle` and `upstream_stage_ids`, which follow `depends_on`, with provider resolution from Artifacts: for each Line, map each Artifact to the Stages of the Line that produce it, then derive edges from each Stage's `input_artifacts`.
- A Line input that a Stage of the same Line also produces counts as two providers.
- Implement `--graph` as in §4.

## 11. Deferred: cardinality

Not implemented in this version, because no live Stage produces or consumes a collection: `asset-set` is one composite Artifact. Add to `docs/core-domain.md`, under "Open questions":

> When a Line needs per-element execution (for example, one clip per scene with independent retries), adopt cardinality: an Artifact reference ending in `[]` is an ordered collection; a Stage that declares an input as one and receives a collection runs once per element, and its outputs are collected in order. At most one input can trigger repetition, a repeated Stage cannot declare collection outputs, an empty collection fails the Stage, and each execution has its own attempts and acceptance.

Also list: a Stage cannot appear twice in one Line.

## 12. Migration of the live Stages

Bump every live Stage to `1.1.0` (acceptance wording and Skill references are guidance or clarification; inputs and outputs do not change). Keep each `objective` and `execution.mode`. `none` below means omit the field. Rename each `inputs`/`outputs` to `input_artifacts`/`output_artifacts` and delete `depends_on`.

| Stage | skills | executor | acceptance |
| --- | --- | --- | --- |
| `content.extract` | `text.extract` | | `source-coverage`: Every key point of the newsletter appears in the brief with a source reference. |
| `video.blueprint.design` | `story.structure`, `visual.storytelling`, `brand.composition` | | `source-coverage`: Every scene and narrative claim traces to a point in the content brief. `brand-consistency`: The visual style follows the brand profile. `scene-completeness`: Every scene states its subject, action, composition and duration. |
| `assets.produce` | `image.sourcing`, `brand.composition` | | `asset-completeness`: Every blueprint scene has at least one asset. `brand-consistency`: Every asset follows the brand profile. `rights-recorded`: Every asset records its source and usage rights. |
| `assets.review` | none | `human` | `asset-review-recorded`: The decision on every asset is recorded with the reviewing role. |
| `timeline.compose` | `scene.sequencing` | | `timeline-completeness`: The timeline places every approved asset in blueprint scene order. `profile-consistency`: Timeline duration and format follow the production profile in the blueprint. |
| `quality.evaluate` | `quality.assessment` | | `quality-policy-evaluated`: Every check the quality policy requires appears in the report with its method, result and evidence. |
| `video.render` | `media.encoding` | `logic` | `media-integrity`: The video plays end to end. `delivery-format-valid`: The video properties match the declared delivery format. |
| `thumbnail.generate` | `keyframe.selection`, `brand.composition` | | `image-integrity`: The thumbnail opens and meets its Artifact contract. `brand-consistency`: The thumbnail follows the brand profile. |
| `subtitles.generate` | `caption.timing` | | `cue-order-valid`: Cues are in time order and do not overlap. `narrative-consistency`: Cue text matches the narrative. |
| `deliverables.package` | none | | `package-completeness`: The package contains the video, thumbnail, subtitles and a manifest. `release-evidence-recorded`: The manifest references the quality report that approved the video. |

Each `id: sentence` pair above is one entry of the `acceptance` mapping. The Line `newsletter-to-video` keeps version `1.0.0`: only its file format changes.

## 13. Tests

Keep `test_premium_artifact_contracts_are_defined` and `test_validator_rejects_a_missing_stage_objective` unchanged. Update or replace the rest, and add one test per new rule:

- `test_media_factory_definitions_are_connected`: unchanged intent, new field names.
- `test_newsletter_to_video_is_one_profile_driven_production_line`: read `input_artifacts` and `output_artifacts`.
- `test_validator_rejects_an_unknown_stage_dependency`: replace with an unknown Stage in the Line `stages` list. `depends_on` no longer exists.
- `test_validator_rejects_a_stage_cycle`: replace with the cycle mutation below.
- `test_validator_rejects_a_stage_input_without_an_upstream_producer`: remove `newsletter` from the Line `input_artifacts`. (The old mutation, an input no Stage produces, now reports a cycle because `video` has a downstream producer.)
- `test_validator_rejects_a_missing_skill_entrypoint`: delete `skills/foundation/text.extract/SKILL.md` (the `motion.image` Skill no longer exists).
- cycle: add `video-blueprint` to the `input_artifacts` of `content.extract`.
- two providers: add `narrative` to the `output_artifacts` of `content.extract`.
- unconsumed Line input: add `video-package` to the Line `input_artifacts` (no Stage consumes it).
- Factory output not produced: add `newsletter` back to the Factory `outputs`.
- orphan Stage: add a Stage file that no Line lists.
- collision: create a Skill with id `video.render` (only possible once §5 has renamed the existing one, so run this test against a copy that keeps the Stage).
- old fields: add `depends_on` to a Stage.
- executor: set `executor: agent` on `video.render`.
- acceptance: an empty `acceptance` mapping, and a criterion id with uppercase letters.
- `--graph`: output for `newsletter-to-video` matches §4.

Note for local runs: the tests copy the repository, so a read-only checkout makes mutation tests fail with `PermissionError`. That is an environment issue, not a test failure.

## 14. Documentation

- `README.md`: states the version in `VERSION`. Update Line, Stage, Skill and Artifact sections and examples to this document. Add the Stage and Skill table and test. Invariants, keeping fourteen:
  - 1: "Every Factory declares a purpose and output Artifact types that its Lines produce."
  - 6: "Every Skill has a reusable responsibility independent of any single Stage, and its id never collides with a Stage id."
  - 8: "Production dependencies follow from the Artifacts each Stage consumes and produces."
- `docs/core-domain.md`: §3 rules (contract, guidance, versioning), §7 Composition paragraph, §9 Evidence, §11 open questions.
- `docs/stage-contract.md`: §7.
- `docs/observability.md`: §8.
- `docs/operations.md`: §9, and update any example that references deleted Artifacts.
- `CONTRIBUTING.md`: update any instruction that mentions `inputs`, `outputs`, `depends_on` or Skills with Stage ids.
- `CHANGELOG.md`: one entry per release, newest first. The 0.7.1 entry lists everything since 0.6.0.

## 15. Scope and use cases

The repository is a reference specification, not a runtime. It contains definitions, schemas, a read-only validator, tests and documentation. It never contains orchestration, adapters, executables, generated Artifact instances or provider configuration. Every Skill defined by a use case is `instructional` or `hybrid` text, not code.

A use case is a complete Factory in `factories/<id>/` plus one document in `docs/use-cases/`. It validates with the same rules as the Media Factory and adds no entity, field or rule.

## 16. Use case: Web Factory

Factory `web` 0.1.0 models producing and maintaining a company website. Documentation: `docs/use-cases/website.md`.

Structure: three Lines connected by Artifacts, because the work is a cycle (build, change, audit) and a Line has a start and an end.

| Line | Input Artifacts | Output Artifacts | Stages |
| --- | --- | --- | --- |
| `website-production` | `company-brief`, `brand-profile` | `site-release`, `quality-report` | `site.plan`, `content.write`, `design.define`, `site.build`, `site.evaluate`, `site.release` |
| `website-maintenance` | `change-request`, `site-baseline`, `brand-profile` | `site-release`, `quality-report` | `change.plan`, `site.update`, `site.evaluate`, `site.release` |
| `website-audit` | `site-release`, `brand-profile` | `site-audit-report`, `change-request` | `site.audit`, `change.propose` |

New Artifacts (1.0.0): `company-brief`, `site-plan`, `site-content`, `design-system`, `site-build`, `site-release`, `site-baseline`, `change-request`, `change-plan`, `site-audit-report`. Reused: `brand-profile`, `quality-report`. New Skills (0.1.0, `skills/web/`, instructional): `information.architecture`, `copy.writing`, `web.auditing`, `change.analysis`. Reused: `brand.composition`, `quality.assessment`.

Design rules the use case demonstrates:

- `site.evaluate` and `site.release` are shared by two Lines. Their inputs are chosen so that every Line that lists them provides each input once.
- A Line cannot receive and produce one Artifact type (two providers). Maintenance receives `site-baseline` and delivers `site-release`.
- `site.release` is a human gate. `site.build` is `deterministic` with `executor: logic`.
- Parallelism (`content.write` and `design.define`) comes from the Artifacts. Per-page repetition would need cardinality (§11).

## 17. Repository version

The repository has one version. The specification, the definitions, the tooling and the documentation share it. There is no separate "format version", and no file name carries a version.

- `VERSION` holds the version, as `MAJOR.MINOR.PATCH`. It is the single source of truth.
- `README.md` states `Version <VERSION>.` near the top.
- The newest `## <version>` heading in `CHANGELOG.md` equals `VERSION`.
- This document has a line `Version: <VERSION>`.
- The validator rejects a repository where any of these disagree.
- A release is a tag `v<VERSION>` on `main`, a GitHub release with the changelog entry as notes, and nothing else. Never move or reuse a tag.
- Bump the version in the same commit as the change that needs it. Format changes are minor, documentation and tooling fixes are patch.
- Tests check that the graph in §4 and the Stage table in §12 equal the definitions, so this document cannot drift from the repository.

## 18. Conformance

- Validation and tests pass.
- No definition uses `inputs`, `outputs`, `depends_on`, `when` or `schema-valid`.
- No file outside `docs/specification.md` and `CHANGELOG.md` mentions a deleted Stage, Artifact or Skill id: `storyboard`, `image` (as an Artifact), `motion-specification`, `video-clip`, `voice-audio`, `media-assets`, `motion.image`, `voice.generate`, `asset.review`.
- `--graph` output matches §4.
- No Stage and Skill share an id. No Stage file is unused.
- Every acceptance entry is an id with one sentence.
- The version agrees across `VERSION`, `README.md`, `CHANGELOG.md` and this document (§17).
- `requirements.txt` still declares no dependencies.
