# reference/artifacts/

Artifact types and their contracts, shared by all Factories.

```text
reference/artifacts/<artifact-id>/artifact.yaml   id, version, description, format, contract
```

- One flat directory per type. A type that no Stage uses is rejected by the validator.
- A business concept such as a page, an article or a customer is a domain Artifact contract here, never a new entity or field.
- Reuse a contract only when its meaning is equal. Keep a domain contract explicit when its validation or acceptance differs.
- Rules: [the specification](../../spec/specification.md). The business meaning of produced Artifacts: [business-output.md](../../spec/business-output.md).
