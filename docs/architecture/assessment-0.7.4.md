# Repository assessment of 0.7.4

Status: historical record. It describes the repository at 0.7.4 and is not updated.

Recorded before any structural change in 0.7.5. Method: read the specification, schemas, validator, tests and fixture, run the baseline, then probe the validator with deliberate mistakes.

## Baseline

| Check | Result |
| --- | --- |
| Commit | `3db1560`, version 0.7.4, tag `v0.7.4` |
| `python3 scripts/validate_definitions.py` | passes (no Factory in the repository) |
| `python3 -m unittest discover -s tests -v` | 23 tests, all pass |
| Definitions in the repository | none. Only `tests/fixtures/example/` (1 Factory, 1 Line, 4 Stages, 2 Skills, 6 Artifacts) |
| Schemas | 7 files. `artifact`, `factory`, `line`, `skill`, `stage` drive the validator. `artifact-instance` and `evidence` are Operations records |

## Inspection

| Step | Finding |
| --- | --- |
| Specification | Normative, ten sections, examples equal to the fixture and checked by a test. Cardinality deferred (section 7). |
| Schemas | No domain-specific field. The evidence `kind` list (`quality_report`, `cost_report`, `failure_report`, `human_feedback`, `benchmark`) is generic. `artifact-instance` has no per-element field, consistent with deferred cardinality. |
| Validator and tests | Rules in section 6 are implemented and tested on the fixture only. |
| Earlier decisions | One repository version (0.7.3). Examples are neutral (0.7.4). Triggers, schedules and runtime stay out of the definition. |
| Missing definitions | `factories/`, `skills/` and `artifacts/` do not exist. They were removed in 0.7.4 and return with the use cases. |

## Inconsistencies found

| # | Finding | How it was found | Resolution in 0.7.5 |
| --- | --- | --- | --- |
| 1 | A Line file that its Factory does not list passes validation. | Probe: an extra Line file in the fixture. | New rule: `Line '<id>': not listed by Factory '<id>'`. |
| 2 | A Skill or an Artifact that no Stage uses passes validation. The 0.7.0 baseline had six such Artifacts and two such Skills, found by hand. | Probe: an unused Skill and Artifact. | New rules: `Skill '<id>': not used by any Stage` and `Artifact '<id>': not used by any Stage`. |
| 3 | A Stage or Line in a directory with no `factory.yaml` passes validation. | Probe: `factories/nofactory/stages/`. | New rule: not inside a Factory directory with a factory.yaml. |
| 4 | The test helper that copies the repository would merge real Factories with the fixture, so a real Skill with the id `text.extract` would break fixture tests. | Reading `copy_repository`. | The copy leaves out the real `factories`, `skills` and `artifacts`. |
| 5 | README and specification said use cases arrive in 0.8.0. | Reading both. | Updated to 0.7.5. |
| 6 | The gap record format in the 0.7.5 brief uses `>` block scalars, which the repository YAML subset does not parse. | Parsing the example. | Gap records use single-line values, as the brief allows (section 10 calls the format documentation, and section 15 forbids treating illustrative YAML as normative without validating it). Supporting block scalars would widen the normative YAML subset, and no definition needs it. This is not a defect. |
| 7 | The brief proposes `docs/specs/` and `tests/conformance/`. 0.7.3 decided one specification file with no version in its name, and the tests are flat. | Comparing with the repository. | Existing conventions kept, as the brief requires (section 5: adapt to the existing repository conventions and do not reorganize without need). The new folders are `docs/use-cases/` and `docs/architecture/`, and `tests/use_cases/`. This is not a defect. |

Items 1 to 3 are conformance defects, not new features: each lets an invalid repository pass. They are the only change to the normative rules in 0.7.5.
