# scripts/

Three dependency-free tools. None is a runtime.

| Script | Use |
| --- | --- |
| `check.py` | Run every check with one command. This is what to run before a commit. |
| `validate_definitions.py` | Validate the definitions. `--graph` prints each Line's inferred graph. `--root <path>` validates another layout, such as the fixture. |
| `report_validation.py` | Compute metrics and test results. `--write` updates the generated blocks in the documents. |

The validator rules are in [the specification](../docs/specification.md#6-validator).
