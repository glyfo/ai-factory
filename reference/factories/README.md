# reference/factories/

One directory per Factory. This is the Factory Definition of a use case.

```text
reference/factories/<id>/
├── factory.yaml        the Factory: purpose, outputs, Lines
├── lines/<line>.yaml   one file per Line
└── stages/<stage>.yaml one file per Stage
```

- The Factory id equals its directory name. Every Line is listed in `factory.yaml`, and every Stage is used by a Line.
- Formats and rules: [the specification](../../spec/specification.md). A Factory is validated like every other definition, with no exception.
- A complete Factory also has a use case document, a graph document, scenarios and a scenario test. See [the use case standard](../use-cases/README.md). An incomplete Factory does not go here.
- To add one, follow [CONTRIBUTING.md](../../CONTRIBUTING.md#add-a-use-case).
