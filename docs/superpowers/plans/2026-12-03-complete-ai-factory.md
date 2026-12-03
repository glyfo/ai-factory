# Complete AI Factory repository implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make the public AI Factory repository an English-language reference implementation of the v0.6.0 architecture.

**Architecture:** The repository keeps the five Core Domain entities in YAML and JSON Schema. A repository validator reads the restricted YAML definition format, validates required fields, resolves references, checks the production graph, and verifies that each Line output has a producing Stage. Separate schemas describe operational Artifact instances and evidence without adding entities to the Core Domain.

**Tech Stack:** Markdown, restricted YAML, JSON Schema Draft 2020-12, Python 3.10 standard library, GitHub Actions.

## Global constraints

- Repository content is English.
- The Core Domain contains Factory, Line, Stage, Skill, and Artifact only.
- Lines support explicit sequential, parallel, convergent, and conditional dependencies through `depends_on` and `when`.
- Production definitions do not name a model provider or runtime.
- A new production definition passes local validation and tests before release.
- The repository uses the Apache License 2.0.

---

### Task 1: Publish the canonical architecture and public repository files

**Files:**
- Modify: `README.md`
- Modify: `CONTRIBUTING.md`
- Modify: `docs/references.md`
- Create: `LICENSE`
- Create: `SECURITY.md`

**Interfaces:**
- Consumes: AI Factory Core Domain Specification v0.6.0 supplied by the user.
- Produces: English public documentation that links the overview, domain reference, operational reference, and contribution rules.

- [ ] **Step 1: Make English the repository language**

Replace all Spanish prose with English. Keep identifiers, paths, and stable domain terms unchanged.

- [ ] **Step 2: Expand the domain reference**

Document entity responsibilities, Artifact definitions and instances, composition patterns, lifecycle, intelligence strategy, boundaries, principles, and all fourteen invariants.

- [ ] **Step 3: Add public repository policies**

Add the unmodified Apache License 2.0 text and a security policy that directs private vulnerability reports to GitHub Security Advisories.

### Task 2: Model explicit production dependencies and operations records

**Files:**
- Modify: `schemas/line.schema.json`
- Modify: `schemas/stage.schema.json`
- Create: `schemas/artifact-instance.schema.json`
- Create: `schemas/evidence.schema.json`
- Modify: `factories/media/lines/newsletter-to-video.yaml`
- Modify: `factories/media/stages/*.yaml`
- Create: `factories/media/stages/motion.generate.yaml`
- Create: `artifacts/{image,motion-specification,video-clip}/artifact.yaml`
- Create: `skills/media/motion.image/{skill.yaml,SKILL.md}`
- Create: `docs/operations.md`

**Interfaces:**
- Consumes: Stage IDs, Artifact IDs and Skill IDs.
- Produces: A directed acyclic graph in which `depends_on` references Stage IDs and `when` records an optional execution condition. Operational records reference Artifact types, versions, producing Stages, runs, validation, and evidence.

- [ ] **Step 1: Define dependency fields**

Add `depends_on` as a list of Stage IDs and `when` as an optional expression string. A Stage without `depends_on` can start when its declared input Artifacts are available.

- [ ] **Step 2: Complete the Media production graph**

Add `motion.generate`, image and video-clip Artifacts, and explicit dependencies for parallel storyboard and audio work, followed by convergent composition.

- [ ] **Step 3: Document operations outside the Core Domain**

Define Artifact instance and Evidence record formats. Explain that runs, costs and traces are operational records, not Core Domain entities.

### Task 3: Enforce repository invariants

**Files:**
- Modify: `scripts/validate_definitions.py`
- Modify: `tests/test_definitions.py`

**Interfaces:**
- Consumes: all definition files in `factories/`, `artifacts/`, and `skills/`.
- Produces: exit code 0 only when every definition has required fields, IDs and versions are unique, references resolve, each Line output has a Stage producer, and Stage dependencies are acyclic and local to the Line.

- [ ] **Step 1: Write failing negative tests**

```python
def test_validator_rejects_an_unknown_stage_dependency() -> None:
    result = validate_repository(copy_with_dependency("missing.stage"))
    assert "unknown Stage dependency" in result.errors

def test_validator_rejects_a_cycle() -> None:
    result = validate_repository(copy_with_cycle())
    assert "cycle" in result.errors
```

- [ ] **Step 2: Validate definition shape and semantics**

Check fields described by each repository schema, semantic versions, duplicate IDs, references, `depends_on`, cycles, and output coverage.

- [ ] **Step 3: Run checks**

Run: `python3 scripts/validate_definitions.py`

Expected: `Definition validation passed.`

Run: `python3 -m unittest discover -s tests -v`

Expected: `OK`.

### Task 4: Run checks on GitHub

**Files:**
- Create: `.github/workflows/validate.yml`

**Interfaces:**
- Consumes: Python 3.10 and the repository validation commands.
- Produces: a GitHub Actions workflow that runs on pushes and pull requests.

- [ ] **Step 1: Add the workflow**

Run `python3 scripts/validate_definitions.py` and `python3 -m unittest discover -s tests -v` in a Python 3.10 GitHub Actions job.

- [ ] **Step 2: Verify the workflow file**

Parse the YAML subset used by the workflow through an independent YAML parser when available, then inspect the committed file for the two commands.

## Coverage review

Task 1 covers language, complete domain documentation, licensing, security, and public references. Task 2 covers composition, the Media example, operational traceability, and the relationship between definitions and execution. Task 3 covers the domain invariants that repository automation can check. Task 4 makes those checks mandatory for later changes.

The repository will still not include a general-purpose orchestration engine or a vendor runtime. The architecture explicitly keeps those concerns outside the Core Domain.
