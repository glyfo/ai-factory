# reference/packages/

Example AIFact packages. Each one is a working directory and the `.aifact` file packed from it, and a test checks that the file holds the same files, with the digests of its inventory. They are fixtures for an implementation of the format and they show the format, not a business: the content is neutral and invented.

| Package | Content | Origin | What it shows |
| --- | --- | --- | --- |
| `plain-note` | One Markdown file | Direct | The smallest package. |
| `inventory-list` | One JSON file with a schema | Direct, by software | Structured content checked by a schema. |
| `product-brief` | Markdown with frontmatter, and a JSON file beside it | Imported | Hybrid content from outside. |
| `design-system` | JSON tokens, an SVG, a PNG and a Markdown file | Unknown | Composite and binary content, with an origin that stays unknown. |
| `static-site` | HTML and CSS | Direct | A website as an Artifact. |

No example comes from a Factory.

To read, validate, pack or accept a package, use an implementation of the format. Core has none: see [artifact-package.md](../../spec/artifact-package.md#implementations).
