# schemas/

JSON Schema contracts, in two groups.

| Group | Schemas | Used by |
| --- | --- | --- |
| Factory Definition | `factory`, `line`, `stage`, `skill`, `artifact` | The validator, on every definition. |
| Factory Operations records | `artifact-instance`, `evidence` | An Operations implementation. See [operations.md](../docs/operations.md). |

The validator reads only the Factory Definition schemas and supports a small subset of JSON Schema. A schema changes only with a demonstrated need, recorded in the [gap register](../docs/architecture/gap-register.md).
