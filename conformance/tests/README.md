# conformance/tests/

Each test file belongs to one validation level. The levels are defined in [the specification](../../spec/specification.md#validation-levels).

| File | Level | Checks |
| --- | --- | --- |
| `test_definitions.py` | Specification conformance | Every validator rule on the fixture, and that the specification examples equal the fixture. |
| `test_factories.py` | Factory conformance | Every Factory under `reference/factories/` passes the validator and is a complete use case. |
| `use_cases/test_<id>_scenarios.py` | Scenario representability | A use case's scenarios are representable, and its gaps and documents agree with its definitions. |
| `test_documentation.py` | Consistency checks, not a level | Generated metrics, one source per rule, names, links and layout. |

`fixtures/example/` is a minimal Factory that exercises the universal rules, apart from any use case. `support.py` has the shared helpers.

Runtime integration and business outcome evaluation need a runtime or real observations, and have no tests here.
