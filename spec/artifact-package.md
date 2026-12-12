# Artifact package

Status: explanatory. The requirements are PKG-001 to PKG-014 of the [Core Specification](specification.md#9-artifact-package), and the manifest has a schema, `schemas/aifact-manifest.schema.json`. AI Factory Core holds no implementation of the format: see [Implementations](#implementations).

An AIFact package carries one Artifact: its contract, its content and optional evidence, in a ZIP archive with the extension `.aifact`. It exists so that an Artifact can be made by one system and used by another without the first one being available, and without a Factory having produced it.

## Position in the architecture

```text
Artifact definition   the reusable contract of a result            artifact.yaml
Artifact content      the materialized result                       files under content/
Artifact instance     identity, origin and validation of one result  an Operations record
Artifact package      a portable representation of the three above   file.aifact
```

The package is not a sixth entity (DEF-001) and not a new Operations record. It holds the contract that already exists, the content that a Stage or a person produced, and the instance information that Operations already records. A Factory is one way to produce the content, and a Factory is not needed to have a package.

```text
Direct production    contract -> producer -> candidate -> validation -> accepted -> package
Factory production   Factory Definition -> Line execution -> candidate -> validation -> accepted -> package
```

## Layout

```text
brand-note.aifact
  mimetype                    first entry, stored: application/vnd.ai-factory.artifact+zip
  manifest.json               identity, entrypoint and inventory
  contract/
    artifact.yaml             the Artifact definition
    schema.json               optional: JSON Schema of the content
    CONTRACT.md               optional: human-readable requirements
  content/                    one file or many
  evidence/                   optional: records that are not trusted until verified
```

The minimum is `mimetype`, `manifest.json`, `contract/artifact.yaml` and one file in `content/`. A working directory has the same layout without the `mimetype` file and without compression, so it can be edited and versioned in Git. An implementation writes the inventory of a working directory and converts it to a package and back.

## Manifest

```json
{
  "package_version": "1.0",
  "artifact": {"id": "plain-note", "version": "1.0.0"},
  "contract": "contract/artifact.yaml",
  "entrypoint": "content/plain-note.md",
  "files": [
    {"path": "content/plain-note.md", "media_type": "text/markdown", "sha256": "<digest>", "size": 71}
  ],
  "instance": {"id": "plain-note-001", "produced_by": {"kind": "direct", "producer": "a person"}}
}
```

Five things carry a version or an identity, and each is stated once.

| What | Where | Meaning |
| --- | --- | --- |
| Package format version | `package_version` | The layout and the manifest. A reader rejects one it does not support. |
| Artifact definition version | `artifact.version`, and `version` in `contract/artifact.yaml` | The contract. They must agree. |
| Artifact instance identity | `instance.id` | One materialized result. Optional. |
| Content revision | Not stored | A new content is a new instance, and a new contract is a new version. |
| Content digest | Computed, never stored in the manifest | The SHA-256 of the sorted lines `<sha256>  <path>` of `content/`. An instance may carry it in `digest`. |

The inventory lists every file except `mimetype` and `manifest.json`. The manifest does not describe itself, so there is no hash that depends on its own value. The origin is not copied: `instance.produced_by` has the shape defined once in the Artifact instance schema.

## Content and contracts

The content is in its native format. The contract states what a valid result is and not how it was made.

| Pattern | Examples | Contract check an implementation can make |
| --- | --- | --- |
| Structured | JSON, YAML, CSV, XML | JSON: `required_fields` of the contract and `contract/schema.json` |
| Narrative | Markdown, plain text | Format only |
| Hybrid | Markdown with frontmatter, Markdown with JSON beside it | The entrypoint |
| Native binary and software | SVG, HTML, PDF, images, audio, video, source code | Format only |

The validator of Core, which reads definitions, evaluates a small subset of JSON Schema (`type` with string, integer, number, boolean, null, array and object, `required`, `properties`, `additionalProperties`, `items`, `enum`, `const`, `pattern`, `minLength`, `maxLength`, `minItems`, `maxItems`, `uniqueItems`, `minimum`, `maximum`, `oneOf`, `anyOf`, `allOf` and `not`). An implementation that evaluates less than the whole of JSON Schema has to report a keyword it does not evaluate and never pass it silently. Semantic and quality requirements are acceptance, and a consumer evaluates them.

## Validation layers

| Layer | Question | Needs a Factory |
| --- | --- | --- |
| Package | Is the archive safe and does it have the layout? | No |
| Integrity | Does every file match the inventory? | No |
| Definition | Is the contract valid, and the one the manifest names? | No |
| Content | Does the content meet the format and structure the contract states? | No |
| Provenance | Is the origin well formed, and what is unknown? | No |
| Acceptance | Does it meet the requirements of one consumer? | No, and the consumer decides |
| Operational | Did a Factory execution conform? | Yes |
| Business | Did it produce value? | Observed results |

A valid package is not an accepted Artifact, an accepted Artifact does not show a conforming execution, and a conforming execution does not show a business outcome. A checksum finds accidental change and does not prove authorship, because whoever changes a file can recompute its digest. Integrity, authenticity, provenance and acceptance are four different things, and a signature is not part of the format.

## Origin

`produced_by` is one of four forms. The first is unchanged from earlier instances.

| Form | Fields | Use |
| --- | --- | --- |
| Factory | `factory_version`, `line`, `stage`, `run` | Made by a Factory execution. |
| Direct | `kind: direct`, `producer` | Made by a person, a model or a program with the contract, with no Factory. |
| Imported | `kind: imported`, `source` | Made elsewhere and brought in. |
| Unknown | `kind: unknown` | Nothing is known. It stays unknown. |

## Consumers

A consumer needs the Artifact id, the contract version, where the content is, its integrity, its own acceptance requirements and the origin, and a package holds all of them. Compatibility is decided by id and major version, and a consumer can ask for a minimum version and for the origins it accepts. Reuse is decided the same way: a compatible, valid package is used before another one is produced.

## Limits

| Limit | Default |
| --- | --- |
| Entries | 1000 |
| One entry | 100 MiB |
| All entries | 512 MiB |
| Compression ratio of an entry | 100 |

An implementation may lower them. It counts the bytes it reads and not the sizes the archive declares, and it applies the limits to a directory as well as to an archive. To pack the same content to the same bytes, it writes entries stored, in path order, with a fixed date and fixed attributes (PKG-008).

## The extension

`.aifact` was chosen because the earlier candidate, `.afa`, is used by the Astrotite archiver and associated with the KiriKiri2 engine. A search of file-extension databases found no entry for `.aifact`, and the names `aifact` were free on PyPI and npm when they were checked. That is not proof that nobody uses it. The format is identified by the first entry and not by the extension, as EPUB and OpenDocument do, so a renamed `.zip` is still recognized, and the media type is defined here and is not registered with IANA.

## Relation to other formats

| Format | What it does | Relation |
| --- | --- | --- |
| BagIt (RFC 8493) | Fixity of a set of files, with checksum manifests | The inventory plays that role. SHA-256 is the digest, as BagIt allows. |
| RO-Crate | Rich metadata in JSON-LD | An exporter can map `artifact`, `files` and `instance` to a crate. |
| OCI artifacts | Artifacts in a registry, by digest | The content digest and the media type can be used as a descriptor. |
| EPUB and OpenDocument | ZIP with a leading `mimetype` | The same identification technique. |

The mappings are informative. No other format is a dependency.

## Implementations

The format is defined here and implemented elsewhere. AI Factory Core has the requirements, the schemas, the validator of definitions and the example packages in `reference/packages/`, and it has no code that reads, validates, packs, unpacks or accepts a package. That belongs to an implementation, such as Atom, and the examples are the fixtures it can be tested with. The commands of an implementation are its own. An implementation is checked against the requirements PKG-001 to PKG-014 and against these fixtures, and a requirement that only an implementation can meet is traced as `implementation` in the [traceability](../conformance/traceability.md).
