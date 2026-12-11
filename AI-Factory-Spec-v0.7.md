# AI Factory v0.7.0 Specification Update

Target repository: `glyfo/ai-factory` (current version 0.6.0).
Intended location in the repository: `docs/specs/v0.7.0.md`.

## 0. Instructions for the implementing agent

1. Read `README.md`, `docs/`, `schemas/`, `factories/`, `skills/`, `artifacts/`, `scripts/validate_definitions.py` and `tests/test_definitions.py` before editing.
2. Work on branch `spec/v0.7`. Commit per section. Do not push unless asked.
3. Stay dependency-free and inside the YAML subset the validator parses: mappings, string scalars, lists of strings. No lists of mappings, inline collections, block scalars or inline comments.
4. Do not add anything this document does not describe. If something seems missing, stop and report it.
5. After each section run `python3 scripts/validate_definitions.py` and `python3 -m unittest discover -s tests -v`. Both must pass.
6. Write in English, in the repository's existing style. No em dashes.

## 1. Summary

| # | Change | Why |
| --- | --- | --- |
| 1 | Rename `inputs`/`outputs` to `input_artifacts`/`output_artifacts` in Stages and Lines. | Makes explicit that Stages consume and produce Artifacts. |
| 2 | Remove `depends_on` and `when` from Stages. The graph is inferred from the Artifacts each Stage consumes and produces. | One source of truth. A Stage no longer encodes its position in a Line. |
| 3 | Add cardinality with the `[]` suffix. A Stage that expects one Artifact and receives a collection runs once per element. | The Media Factory produces one clip per scene and nothing could express it. |
| 4 | Acceptance criteria are plain-language sentences. | The current ids resolve to nothing. |
| 5 | Separate Stages from Skills: a naming rule, seven Skill renames, a collision check. | Five Skills duplicated Stage ids and restated Stage objectives. |
| 6 | Remove dead or contradictory content. | Less to maintain, fewer inconsistencies. |
| 7 | Document trace conventions in `docs/operations.md`. | Comparable traces across runtimes. No definition changes. |

Nothing else changes. The model keeps five entities: Factory, Line, Stage, Skill, Artifact.

## 2. Stage

### File format

One file per Stage: `factories/<factory>/stages/<stage-id>.yaml`.

```yaml
id: motion.generate
version: 0.2.0
objective: Animate one scene from its motion specification and the image it references.

input_artifacts:
  - motion-specification
  - image[]

output_artifacts:
  - video-clip

skills:
  - motion.image

execution:
  mode: adaptive

acceptance:
  - The clip animates the image named in image_reference.
  - The clip duration matches duration_seconds in the motion specification.
  - The movement follows the motion specification.
```

| Field | Required | Meaning |
| --- | --- | --- |
| `id` | yes | Production step name, `<subject>.<verb>`. |
| `version` | yes | Semver. |
| `objective` | yes | The transformation, in one sentence. |
| `input_artifacts` | no | Artifact ids consumed. `[]` suffix means a collection (§4). |
| `output_artifacts` | yes | Artifact ids produced. At least one. |
| `skills` | no | Skill ids the Stage uses. |
| `execution.mode` | yes | `exploratory`, `adaptive`, `guided` or `deterministic`. |
| `acceptance` | yes | Plain-language criteria. At least one. |

Removed: `depends_on`, `when`, `inputs`, `outputs`.

### Contract and guidance

- **Contract:** `objective`, `input_artifacts`, `output_artifacts`, `acceptance`. Consumers depend on it.
- **Guidance:** `skills`, `execution`. The implementation can change them while it meets the contract.

Every output is always validated against its Artifact contract. Do not write that as an acceptance criterion.

### Versioning

- **Major:** change to the contract that can break a consumer or reject a previously accepted result (remove or change an input, change an output or its cardinality, tighten acceptance).
- **Minor:** change to the guidance, or a new acceptance criterion that previously accepted results still pass.
- **Patch:** wording only.

## 3. Line

### File format

One file per Line: `factories/<factory>/lines/<line-id>.yaml`.

```yaml
id: newsletter-to-video
version: 0.2.0

input_artifacts:
  - newsletter
  - brand-profile

output_artifacts:
  - video
  - thumbnail
  - subtitles

stages:
  - content.extract
  - narrative.design
  - storyboard.design
  - assets.generate
  - motion.generate
  - audio.generate
  - video.compose
  - video.render
  - thumbnail.generate
  - subtitles.generate
```

A Line declares what it receives, what it delivers and which Stages take part. It does not declare edges.

### Inferred graph

A Stage runs after the Stage that produces each of its input Artifacts. Order and parallelism follow from the Artifacts. If a Stage must run after another without consuming anything from it, an Artifact is missing.

`python3 scripts/validate_definitions.py --graph` prints the inferred graph of every Line, marking repeated Stages (§4). Example output:

```text
newsletter-to-video 0.2.0
  content.extract      <- newsletter
  narrative.design     <- content.extract
  storyboard.design    <- narrative.design, brand-profile
  assets.generate      <- storyboard.design, brand-profile
  motion.generate      <- assets.generate  (x per motion-specification)
  audio.generate       <- narrative.design
  video.compose        <- motion.generate, audio.generate
  video.render         <- video.compose
  thumbnail.generate   <- video.render, brand-profile
  subtitles.generate   <- video.render, narrative.design
```

Without `--graph`, the script behaves as today.

## 4. Cardinality

| Reference | Meaning |
| --- | --- |
| `video-clip` | Exactly one. |
| `video-clip[]` | An ordered collection of one or more. |

Rules:

1. **Repeat.** If a Stage declares an input as one and its provider produces a collection, the Stage runs once per element. Every other input reaches each execution whole.
2. **Collect.** Each output of a repeated Stage becomes a collection, in the same order as the elements.
3. **One repeat source.** At most one input of a Stage can trigger repetition.
4. **No nesting.** A repeated Stage cannot declare a collection output.
5. **No wrapping.** An input declared as a collection cannot be provided as one.
6. **Empty collection.** Repetition over zero elements fails the Stage.
7. **Independent executions.** Each execution has its own attempts and acceptance. A runtime may run them in parallel and retries only the ones that fail.

Example from the Media Factory:

```text
assets.generate   → image[], motion-specification[]        (one per scene)
motion.generate   expects one motion-specification
                  → runs once per scene → video-clip[]
video.compose     expects video-clip[] → one timeline
```

## 5. Stage and Skill

| | Stage | Skill |
| --- | --- | --- |
| Answers | **What** transformation happens and what is accepted. | **How** to do a kind of work well. |
| Owns | Objective, Artifacts in and out, acceptance. | Instructions, knowledge, examples, code. |
| Knows | The Artifacts it consumes and produces. | A technique. Never which Line, Stage or Artifact uses it. |
| Named as | A production step: `video.render`. | A capability: `media.encoding`. |

Test: *if it is replaced, does the accepted output of the Line change?* Yes: Stage. No: Skill.

A Skill never declares Artifacts or acceptance (`schemas/skill.schema.json` already forbids them; keep it so).

### Renames

Rename Skills only. Move each directory, update `id`, set `version: 0.2.0`, and rewrite `description` and `SKILL.md` to describe the technique, removing sentences that restate a Stage objective or name a Line. Keep every substantive instruction.

| Current Skill | New Skill | Capability |
| --- | --- | --- |
| `narrative.design` | `story.structure` | Structure content into beats with a beginning, development and close, each mapped to a source point. |
| `video.compose` | `av.synchronization` | Align visual and audio segments on a shared timeline and report gaps. |
| `video.render` | `media.encoding` | Encode media to a declared delivery format and verify the file properties. |
| `thumbnail.generate` | `keyframe.selection` | Choose or produce one representative still from a video. |
| `subtitles.generate` | `caption.timing` | Produce timed text cues that match spoken audio. |
| `image.generate` | `image.sourcing` | Generate or select images and record source and rights. |
| `voice.generate` | `speech.synthesis` | Produce narration audio from text, preserving wording and order. |

Unchanged: `text.extract`, `visual.storytelling`, `brand.composition`, `motion.image`.

## 6. Cleanup

- `factories/media/factory.yaml`: remove `newsletter` from `outputs` (no Line produces it). Bump the Factory to `0.2.0`.
- Delete `artifacts/media-assets/` (no Stage uses it).
- `README.md`: remove the composite Artifact example (`components`); the schema does not support it.
- `docs/core-domain.md` and `docs/operations.md`: replace "Evidence is an Artifact" with "Evidence is an operations record, like a Run. It is not a Core Domain entity."

## 7. Trace conventions

Add a section "Trace conventions" to `docs/operations.md`. No definition file changes.

Text to include:

> Definitions describe what should happen. A trace records what happened. A runtime that emits OpenTelemetry traces for AI Factory Runs uses these conventions so traces from different runtimes are comparable. Definitions never reference tracing; they contribute only their ids and versions.

| AI Factory | OpenTelemetry |
| --- | --- |
| Run | Trace, root span `run <line-id>` |
| Stage execution (one per element when repeated) | Span `stage <stage-id>` |
| Attempt | Child span `attempt <n>` |
| Skill use | Span `execute_tool <skill-id>` |
| Model and tool calls | GenAI semantic conventions (`gen_ai.*`), pinned version |
| Artifact produced | Span event `artifact.produced` |
| Artifact consumed | Span link to the span that produced it |
| Acceptance result | Span event `acceptance.result` |

Attributes:

| Attribute | On |
| --- | --- |
| `aif.factory.id`, `aif.factory.version` | Run |
| `aif.line.id`, `aif.line.version` | Run |
| `aif.run.id` | Run |
| `aif.stage.id`, `aif.stage.version` | Stage execution |
| `aif.item` | Stage execution, when repeated (zero-based index) |
| `aif.attempt` | Attempt |
| `aif.artifact.id`, `aif.artifact.type`, `aif.artifact.digest` | `artifact.produced` event |
| `aif.acceptance.criterion`, `aif.acceptance.passed` | `acceptance.result` event |

State that the OpenTelemetry GenAI conventions are still in Development status and that a runtime must record the version it emits.

Also in `docs/operations.md`: a repeated Stage has one execution per element, each with its own lifecycle. The Stage is `done` when every element is `done`, `failed` when any element cannot recover. In `schemas/artifact-instance.schema.json`, `produced_by` gains optional `item` (string).

## 8. Validator

| Rule | Error |
| --- | --- |
| Stage and Line schemas use `input_artifacts`/`output_artifacts`; old field names and `depends_on`/`when` are rejected. | existing `unsupported field` message |
| Every Artifact reference resolves after stripping `[]`. | existing unknown Artifact message |
| Every Stage in a Line exists. | existing message |
| Each Stage input has a provider: a Line input or a Stage in the same Line. | `Line '<id>': Stage '<stage>' input '<artifact>' has no provider` |
| Each Stage input has exactly one provider. | `Line '<id>': Stage '<stage>' input '<artifact>' has more than one provider` |
| The inferred graph is acyclic. | `Line '<id>': Stage dependencies contain a cycle` |
| At most one input triggers repetition (§4.3). | `Line '<id>': Stage '<stage>' receives more than one collection for single inputs` |
| A repeated Stage declares no collection output (§4.4). | `Line '<id>': repeated Stage '<stage>' cannot declare collection output '<artifact>'` |
| A collection input is not provided as one (§4.5). | `Line '<id>': Stage '<stage>' input '<artifact>' expects a collection but receives one` |
| Every Line output is produced with the declared cardinality. | existing message, or `Line '<id>': output '<artifact>' cardinality does not match` |
| Every Line input is consumed by some Stage. | `Line '<id>': input '<artifact>' is not consumed` |
| Every Factory output is produced by one of its Lines. | `Factory '<id>': no Line produces output '<artifact>'` |
| Stage and Skill ids never collide. | `Skill '<id>': id collides with Stage '<id>'` |
| `acceptance` has at least one non-empty sentence. | schema error |

Implement `--graph` as described in §3.

## 9. Media Factory migration

All Stages bump to `0.2.0`. The Line bumps to `0.2.0`.

| Stage | input_artifacts | output_artifacts | skills | acceptance |
| --- | --- | --- | --- | --- |
| `content.extract` | `newsletter` | `content-brief` | `text.extract` | Every key point of the newsletter appears in the brief with a source reference. |
| `narrative.design` | `content-brief` | `narrative` | `story.structure` | Every narrative beat maps to a point in the brief. The narrative adds no unsupported claims. |
| `storyboard.design` | `narrative`, `brand-profile` | `storyboard` | `visual.storytelling`, `brand.composition` | Every scene maps to one narrative beat, in narrative order. Every scene states subject, action, composition and transition. The visual style follows the brand profile. |
| `assets.generate` | `storyboard`, `brand-profile` | `image[]`, `motion-specification[]` | `image.sourcing`, `brand.composition` | Every scene has one motion specification. Every motion specification references an image in the output. Every image follows the brand profile and records its source and rights. |
| `motion.generate` | `motion-specification`, `image[]` | `video-clip` | `motion.image` | The clip animates the image named in image_reference. The clip duration matches duration_seconds. The movement follows the motion specification. |
| `audio.generate` | `narrative` | `voice-audio` | `speech.synthesis` | The narration preserves the narrative wording and order. The audio plays without gaps or clipping. |
| `video.compose` | `video-clip[]`, `voice-audio` | `timeline` | `av.synchronization` | The timeline places every clip once, in scene order. Audio and scene boundaries are aligned. |
| `video.render` | `timeline` | `video` | `media.encoding` | The video plays end to end. Its properties match the declared delivery format. |
| `thumbnail.generate` | `video`, `brand-profile` | `thumbnail` | `keyframe.selection`, `brand.composition` | The thumbnail represents the video. It follows the brand profile. |
| `subtitles.generate` | `video`, `narrative` | `subtitles` | `caption.timing` | Cues are in time order and do not overlap. Cue text matches the narration. |

Each acceptance cell is a list: one sentence per list item. Keep the `execution.mode` each Stage has today. Update `objective` where it contradicts cardinality (`assets.generate`: "Generate the images and motion specifications for every storyboard scene."; `motion.generate`: as in §2).

## 10. Tests

Rewrite `tests/test_definitions.py` around the new rules. Keep the positive full-repository test and the existing objective and entrypoint tests. Add one test per rule in §8, mutating the Media Factory:

- input with no provider: remove `assets.generate` from the Line
- two providers: add `narrative` to `content.extract` outputs
- cycle: add `narrative` to `content.extract` inputs
- two repeat sources: change `motion.generate` input `image[]` to `image`
- repeated Stage with collection output: change `motion.generate` output to `video-clip[]`
- collection expected, one received: change `assets.generate` output `motion-specification[]` to `motion-specification` while `video.compose` keeps `video-clip[]`
- unconsumed Line input: add `thumbnail` to Line `input_artifacts`
- Factory output not produced: add `newsletter` back to Factory `outputs`
- Stage and Skill collision: create a Skill with id `video.render`
- old field names: add `depends_on` to a Stage
- `--graph` prints `motion.generate` with `(x per motion-specification)`

## 11. Documentation

- `README.md`: version 0.7.0. Update the Line, Stage, Skill and Artifact sections and examples to §2 to §5. Add a short Cardinality section with the §4 example. Add the Stage and Skill table and test. Update the reference production graph to show `motion-specification[]`, `video-clip[]` and "x per scene". Update the repository layout if needed. Invariants, keeping fourteen:
  - 1: "Every Factory declares a purpose and output Artifact types that its Lines produce."
  - 6: "Every Skill has a reusable responsibility independent of any single Stage, and its id never collides with a Stage id."
  - 8: "Production dependencies follow from the Artifacts each Stage consumes and produces."
  - 9: "Producer and consumer Artifact contracts and cardinalities are compatible."
- `docs/core-domain.md`: contract and guidance, versioning rule (§2). Evidence wording (§6). Remaining open question: a Stage cannot appear twice in the same Line.
- `docs/operations.md`: §7.
- `CHANGELOG.md`: create with a 0.7.0 entry listing the breaking changes (field renames, `depends_on`/`when` removed, acceptance format, seven Skill renames, `media-assets` removed) and the additions (`[]` cardinality, `--graph`, trace conventions).
- Save this document as `docs/specs/v0.7.0.md`.

## 12. Done when

- Validation and tests pass.
- No definition uses `inputs`, `outputs`, `depends_on` or `when`.
- `--graph` output for `newsletter-to-video` matches §3.
- No Stage and Skill share an id.
- Every acceptance entry is a sentence.
- `requirements.txt` still declares no dependencies.
