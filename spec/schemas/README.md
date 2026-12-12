# spec/schemas/

JSON Schema contracts, in three groups.

| Group | Schemas | Used by |
| --- | --- | --- |
| Factory Definition | `factory`, `line`, `stage`, `skill`, `artifact` | The validator, on every definition. |
| Factory Operations records | `run`, `stage-execution`, `attempt`, `artifact-instance`, `evidence` | An Operations implementation. See [operations.md](../operations.md). |
| Artifact package | `aifact-manifest` | A tool that reads a package. See [artifact-package.md](../artifact-package.md). |

The validator reads the Factory Definition schemas, and it uses a small subset of JSON Schema. An implementation that reads packages reads the manifest schema and the instance schema. A schema changes only with a demonstrated need.
