# reference/artifacts/

Artifact types and their contracts, shared by all Factories.

```text
reference/artifacts/<artifact-id>/artifact.yaml   id, version, description, format, contract
```

- One flat directory per type. A type that no Stage uses is rejected by the validator.
- A business concept such as a page, an article or a customer is a domain Artifact contract here, never a new entity or field.
- Reuse a contract only when its meaning is equal. Keep a domain contract explicit when its validation or acceptance differs.
- Rules: [the specification](../../spec/specification.md). The business meaning of produced Artifacts: [business-output.md](../../spec/business-output.md).

## Contract format

A contract lists `required_fields`. It can also declare `entry_fields`: for a required field that holds a list of entries, the fields of each entry. A field that is not listed there holds a single value.

```yaml
contract:
  required_fields:
    - assumptions
  entry_fields:
    assumptions:
      - statement
      - evidence
```

`entry_fields` is a convention of this repository. The specification does not define it and the validator does not read it. A test checks that it is consistent: every key is a required field, and every value is a list of distinct field names. Whether an instance follows its contract is checked by Operations, and this repository holds no instance. Declare it where an acceptance criterion speaks about what each entry holds.
