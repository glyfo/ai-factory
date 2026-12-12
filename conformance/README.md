# conformance/

The conformance framework: the tools and tests that verify the specification, the Factories and the documents. Nothing here is a runtime.

| Path | Use |
| --- | --- |
| `check.py` | Run every check with one command. This is what to run before a commit. |
| `validate_definitions.py` | Validate the definitions. `--graph` prints each Line's inferred graph. `--root <path>` validates another layout, such as the fixture. |
| `report_validation.py` | Compute metrics and test results. `--write` updates the generated blocks in the documents. |
| `tests/` | The tests, by validation level. See [tests/README.md](tests/README.md). |

The validation rules are in [the specification](../spec/specification.md#6-validation-rules). All three scripts use only the Python standard library.
