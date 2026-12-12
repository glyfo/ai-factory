# Reference material

These sources guide implementation choices. They do not add entities to the Factory Definition model.

| Topic | Resource | Use in AI Factory |
| --- | --- | --- |
| Artifact contracts | [JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12/json-schema-core.html) | Define Artifact, Stage, and Line contracts. |
| Schema design | [Understanding JSON Schema](https://json-schema.org/understanding-json-schema/) | Learn the validation vocabulary used in `spec/schemas/`. |
| Acceptance evaluation | [OpenAI evaluation guide](https://developers.openai.com/api/docs/guides/evals) | Design Stage acceptance evaluations. |
| Production traces | [OpenTelemetry traces](https://opentelemetry.io/docs/concepts/signals/traces/) | Record operations evidence outside production definitions. |
| Risk management | [NIST AI Risk Management Framework](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10) | Define governance and risk controls for Engineering and Operations. |

Keep provider-specific guidance in a Skill package, runtime configuration, or operations repository. Do not add it to a Factory, Line, or Stage contract.
