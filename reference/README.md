# reference/

Use cases: AI Factories built with Core to show that Core applies to a business domain. They are separate from the specification. The specification does not depend on them, and a use case never redefines a rule of the specification.

| Path | What it holds |
| --- | --- |
| `factories/` | One directory per Factory, with its Lines and Stages. |
| `skills/` | Skill definitions, in groups. |
| `artifacts/` | Artifact type definitions and contracts. |
| `use-cases/` | The use case standard and template, one document per use case with its graph and scenarios, and the candidates. |

## Use cases

| Use case | Status | Document | What it shows |
| --- | --- | --- | --- |
| Web Factory (`web`) | Complete, validated for representability | [web.md](use-cases/web.md) | A persistent business asset, a company's digital presence, built, maintained and evolved by finite Lines that connect through Artifacts. Its size is in the [use case document](use-cases/web.md#web-factory-metrics). |
| GTM, Media, Software | Candidates, next | [candidates.md](use-cases/candidates.md) | Producing the inputs of another Factory and per-element production (GTM), per-element production (Media), incremental production with dependencies (Software). |
| Knowledge, Research, Education, Marketing | Candidates, later | [candidates.md](use-cases/candidates.md) | See the document. |

The [use case standard](use-cases/README.md) gives the structure and the rules, and the [template](use-cases/TEMPLATE.md) is the starting point. The steps to add one are in [CONTRIBUTING.md](../CONTRIBUTING.md#add-a-use-case).
