# conformance/tests/

Each test file belongs to one validation level. The levels are defined in [the validation levels](../validation-levels.md).

| File | Level | Checks |
| --- | --- | --- |
| `test_definitions.py` | Specification conformance | Every validator rule on the fixture, and that the specification examples equal the fixture. |
| `test_records.py` | Specification conformance | Valid and invalid Run, Stage execution and Attempt records against their schemas. |
| `test_packages.py` | Specification conformance | The material Core owns for AIFact packages: the origin schema, the schema subset and the example packages as fixtures. No package is read, packed or accepted here. |
| `test_factories.py` | Factory conformance | Every Factory under `reference/factories/` passes the validator and is a complete use case. |
| `use_cases/test_scenarios.py` | Scenario representability | The scenarios of every use case are representable, and each use case document and graph agree with its definitions. |
| `test_documentation.py` | Consistency checks, not a level | Generated metrics, one source per rule, names, links and layout. |

`fixtures/example/` is a minimal Factory that exercises the universal rules, apart from any use case. `support.py` has the shared helpers.

Runtime integration and business outcome evaluation need a runtime or real observations, and have no tests here.
