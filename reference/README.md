# reference/

Use cases: AI Factories built with Core to show that Core applies to a business domain. They are separate from the specification. The specification does not depend on them, and a use case never redefines a rule of the specification.

| Path | What it holds |
| --- | --- |
| `factories/` | One directory per Factory, with its Lines and Stages. |
| `skills/` | Skill definitions, in groups. |
| `artifacts/` | Artifact type definitions and contracts. |
| `packages/` | Example AIFact packages, each as a working directory and as a `.aifact` file. |
| `use-cases/` | The use case standard and template, one document per use case with its graph and scenarios, and the candidates. |

## Use cases

| Use case | Status | Document | What it shows |
| --- | --- | --- | --- |
| Web Factory (`web`) | Complete, validated for representability | [web.md](use-cases/web.md) | A persistent business asset, a company's digital presence, built, maintained and evolved by finite Lines that connect through Artifacts. Its size is in the [use case document](use-cases/web.md#web-factory-metrics). |
| Business Factory (`business`) | Complete, validated for representability | [business.md](use-cases/business.md) | The root of the other Factories: what a company is and can do, stated from an incomplete description, with the unknowns recorded and the owner's confirmation. |
| GTM Factory (`gtm`) | Complete for its initial scope, validated for representability | [gtm.md](use-cases/gtm.md) | The market view, the approved market position and the approved brand that other Factories take as their starting point. The brand (platform and identity) is defined. Offers, commercial model, assets and learning are not defined yet. |
| Media, Sales, Software | Candidates, next | [candidates.md](use-cases/candidates.md) | Per-element production (Media), production per account (Sales) and incremental production with dependencies (Software). |
| Research, Education | Candidates, later | [candidates.md](use-cases/candidates.md) | See the document. |

The [use case standard](use-cases/README.md) gives the structure and the rules, and the [template](use-cases/TEMPLATE.md) is the starting point. The steps to add one are in [CONTRIBUTING.md](../CONTRIBUTING.md#add-a-use-case).

## Versions and ownership

A Factory has its own version, in its `factory.yaml`, and it changes without a release of Core. The owner of an Artifact contract is the Factory that produces it. If no Factory produces it, the owner is the only Factory that consumes it. If several Factories consume it and none produces it, the owner is undecided, and the Artifact is waiting for the Factory that will produce it. `python3 conformance/validate_definitions.py --consumers <artifact>` prints the owner, the producers and every consumer. Check it before you change a contract that another Factory uses.

`python3 conformance/validate_definitions.py --factory <id>` validates one Factory with the Artifacts and Skills it uses. `check.py` runs it for every Factory.
