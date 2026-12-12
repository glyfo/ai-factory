# reference/skills/

Reusable techniques, shared by all Factories. A Skill is instructions, never code.

```text
reference/skills/<group>/<skill-id>/
├── skill.yaml   id, version, description, implementation
└── SKILL.md     the instructions
```

- `foundation/` holds Skills whose meaning is the same in any domain. A domain group, such as `web/`, holds Skills specific to that domain.
- A Skill describes a technique and never names a Line, Stage or Artifact. It is named as a capability, not as a production step.
- Reuse a Skill only when its meaning is equal. Do not share one because the names look alike.
- A Skill that no Stage uses is rejected by the validator.
- Rules: [the specification](../../spec/specification.md#stage-and-skill).
