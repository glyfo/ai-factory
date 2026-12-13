# Validation report

Status: evidence, not normative. The blocks between `generated` markers are written by `python3 conformance/report_validation.py --write` from the definitions and from the tests that were run. Do not edit them by hand. A test fails when a block is out of date. The text outside the blocks is written by hand.

The five validation levels are defined in [the validation levels](validation-levels.md). Results are reported by level, and the size of the architecture is reported apart from the size of a use case.

## Architecture metrics

These describe the architecture and its conformance framework. They do not depend on any use case.

<!-- generated:architecture -->
| Metric | Value | Source |
| --- | --- | --- |
| Core entities | 5 | spec/specification.md, Entities |
| Validator rules | 18 | spec/specification.md section 6 |
| Validation levels | 5 | conformance/validation-levels.md |
| Definition schemas | 11 | spec/schemas/ |
| Conformance fixture Stages | 4 | conformance/tests/fixtures/example/ |
<!-- /generated:architecture -->

## Use case metrics

Each use case reports its own metrics, generated into its document, and they are not the size of AI Factory: [Web Factory](../reference/use-cases/web.md#web-factory-metrics) and [GTM Factory](../reference/use-cases/gtm.md#gtm-factory-metrics). They are not repeated here, so that a change to a Factory does not change this report.

## Tests by validation level

The number of tests defined in each file, counted from the source.

<!-- generated:tests -->
| Validation level | Tests defined | Tests |
| --- | --- | --- |
| Specification conformance | 51 | `conformance/tests/test_definitions.py`, `conformance/tests/test_packages.py`, `conformance/tests/test_records.py` |
| Factory conformance | 13 | `conformance/tests/test_factories.py` |
| Scenario representability | 12 | `conformance/tests/use_cases/test_scenarios.py` |
| Runtime integration | 0 | none in this repository |
| Business outcome evaluation | 0 | none in this repository |
| Consistency checks (not a validation level) | 18 | `conformance/tests/test_documentation.py` |
<!-- /generated:tests -->

## Executed results

The result of running each group of tests with `python3 -m unittest discover -s tests -p <file>` when the report was generated. A level that cannot be executed in this repository is shown as not executed.

<!-- generated:executed -->
| Validation level | Tests run | Result |
| --- | --- | --- |
| Specification conformance | 51 | passed |
| Factory conformance | 13 | passed |
| Scenario representability | 12 | passed |
| Runtime integration | 0 | not executed: needs a runtime or observed results |
| Business outcome evaluation | 0 | not executed: needs a runtime or observed results |
<!-- /generated:executed -->

`python3 conformance/validate_definitions.py` also passes, and `--graph` output equals `reference/use-cases/web/graph.md`. Specification conformance covers the universal rules on the conformance fixture. Factory conformance covers every Factory under `reference/factories/` with the same validator. Scenario representability is checked statically, and a scenario classed `representable` means only that its Lines, Artifacts and criteria exist and its Artifacts can flow between its Lines.

## What was not validated

- No Run, Stage execution, acceptance verdict or publication was executed. This repository has no runtime. Runtime integration is not executed.
- No business outcome was observed. Business outcome evaluation is not executed. The business value in the use case documents is intended value.
- Scenarios classed `runtime-integration` and `outcome-evaluation` are not validated, and no scenario is reported as passed.
- The tests check that acceptance criteria exist and are referenced. They do not judge whether a sentence is a good criterion or whether the set is enough.
- The Web Factory content is designed from a brief. Practitioners have not reviewed it, and no company has used it.
- Whether the limits that the Web Factory shows (optional inputs, collections) are needs of the architecture or only of one domain needs a second use case.

## Remaining limitations

There are no unresolved validation failures.
