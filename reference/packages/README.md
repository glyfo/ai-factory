# reference/packages/

Example AIFact packages. Each one is a working directory and the `.aifact` file packed from it, and a test checks that the file is exactly what the directory packs to. They show the format, not a business: the content is neutral and invented.

| Package | Content | Origin | What it shows |
| --- | --- | --- | --- |
| `plain-note` | One Markdown file | Direct | The smallest package. |
| `inventory-list` | One JSON file with a schema | Direct, by software | Structured content checked by a schema. |
| `product-brief` | Markdown with frontmatter, and a JSON file beside it | Imported | Hybrid content from outside. |
| `design-system` | JSON tokens, an SVG, a PNG and a Markdown file | Unknown | Composite and binary content, with an origin that stays unknown. |
| `static-site` | HTML and CSS | Direct | A website as an Artifact. |
| `business-strategy` | One JSON file | Factory (`business`) | The contract of the Business Factory, taken by the GTM Factory. |
| `positioning-statement` | One JSON file | Factory (`gtm`) | The contract of the GTM Factory, taken by the Web Factory. |

The two Factory packages carry the same contract as `reference/artifacts/`, and a test keeps them equal. Their instance record shows an origin, and the Run named in it is an example: no Run was executed.

```text
python3 conformance/aifact.py validate reference/packages/plain-note.aifact
python3 conformance/aifact.py inspect reference/packages/plain-note.aifact
python3 conformance/aifact.py accept reference/packages/business-strategy.aifact --id business-strategy --major 2
```
