# Reference material

These resources inform implementation decisions. They do not change the five-entity Core Domain.

| Topic | Resource | Use in AI Factory |
| --- | --- | --- |
| Artifact contracts | [JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12/json-schema-core.html) | Define and validate Artifact, Stage and Line contracts. |
| Contract design | [Understanding JSON Schema](https://json-schema.org/understanding-json-schema/) | Learn the validation vocabulary used by the `schemas/` directory. |
| Acceptance evaluation | [OpenAI evaluation guide](https://developers.openai.com/api/docs/guides/evals) | Design evaluations for Stage acceptance criteria. |
| Production traces | [OpenTelemetry traces](https://opentelemetry.io/docs/concepts/signals/traces/) | Record operational evidence without changing domain definitions. |
| Risk management | [NIST AI Risk Management Framework](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10) | Define governance and risk controls around Factory Engineering and Operations. |

Keep provider-specific implementation guidance outside Factory, Line and Stage contracts. Put it in a Skill package, a runtime configuration or an operations repository.
