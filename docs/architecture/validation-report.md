# Validation report, 0.7.5

What was actually run, and what was not. Nothing here is estimated.

## Executed

| Command | Result |
| --- | --- |
| `python3 scripts/validate_definitions.py` | Passes. 1 Factory, 9 Lines, 42 Stages, 15 Skills, 50 Artifacts. |
| `python3 scripts/validate_definitions.py --graph` | Prints the graph of all 9 Lines. The output equals `docs/use-cases/web/graph.md`. |
| `python3 scripts/validate_definitions.py --root tests/fixtures/example` | Passes. The fixture is a separate Factory. |
| `python3 -m unittest discover -s tests -v` | 46 tests, all pass. |

The 46 tests are:

| Group | Tests | What it checks |
| --- | --- | --- |
| `tests/test_definitions.py` | 26 | Specification conformance on the fixture: every validator rule has a negative test, version agreement, and the specification examples equal the fixture. Includes the three rules added in 0.7.5. |
| `tests/test_factories.py` | 7 | Every Factory directory validates, lists exactly its Lines and Stages, outputs equal Line outputs, purpose states the business value, Skills name no Line, Stage or Artifact, every human gate names a role, graphs print. |
| `tests/use_cases/test_web_scenarios.py` | 13 | The 22 scenarios exist and are well formed. Their Lines, input and output Artifacts and acceptance criteria exist. Artifacts flow between each scenario's Lines. The gap register is well formed and its evidence exists. The graph and scenario tables in the documents equal the definitions. |

The scenario tests were checked by mutation: removing a materialized Artifact from a scenario and renaming a criterion each made a test fail, and restoring them made it pass.

## Scenario results

| Class | Scenarios | Meaning |
| --- | --- | --- |
| `representable` | 19 | The definitions contain what the scenario needs and its Artifacts flow between its Lines. Checked statically. |
| `runtime-integration` | 2 (WEB-16, WEB-18) | Need execution or external effects. Not validated. |
| `outcome-evaluation` | 1 (WEB-14) | Needs real observations. Not validated. |

"Representable" is not "executed". No Run was executed in this repository, and no scenario is reported as passed.

## Not validated

- No Run, Stage execution, acceptance verdict or publication was executed. The repository has no runtime.
- Concurrency (WEB-16), publication failure (WEB-18) and delayed outcomes (WEB-14) need a runtime or real observations.
- The tests check that acceptance criteria exist and are referenced. They do not judge whether a sentence is a good criterion or whether the set is sufficient.
- The domain content is designed from the brief, not reviewed by practitioners and not tested against a real company.
- Whether the confirmed gaps are real needs of the architecture or artifacts of one domain. That needs a second use case.

## Remaining limitations

Fifteen gaps are recorded in the [gap register](gap-register.md). Two are Confirmed ([GAP-001](gap-register.md#gap-001), [GAP-002](gap-register.md#gap-002)), three are Candidates ([GAP-007](gap-register.md#gap-007), [GAP-008](gap-register.md#gap-008), [GAP-011](gap-register.md#gap-011)), five are deferred to Operations or runtime, four are resolved, and one is rejected. There are no unresolved validation failures.
