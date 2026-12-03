# AI Factory repository bootstrap implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Create a versioned, documentation-first AI Factory repository that makes the Factory, Line, Stage, Skill, and Artifact model executable and easy to adopt.

**Architecture:** The repository stores production definitions as YAML and contracts as JSON Schema. A Media Factory example connects a newsletter-to-video Line to reusable Artifacts and Skills. The root README explains the production lifecycle and gives a contributor a concrete first change.

**Tech Stack:** Markdown, a restricted YAML subset, JSON Schema Draft 2020-12, Python 3.10 standard library.

## Global constraints

- The Core Domain contains only Factory, Line, Stage, Skill, and Artifact.
- Definitions remain independent of models, vendors, orchestration, and infrastructure.
- Every Stage declares inputs, outputs, and verifiable acceptance criteria.
- All examples use synthetic, public-safe data.

---

### Task 1: Create the repository guide and contribution boundaries

**Files:**
- Create: `README.md`
- Create: `CONTRIBUTING.md`
- Create: `.gitignore`

**Interfaces:**
- Consumes: Core Domain Specification v0.6.0.
- Produces: A documented repository with a single, named path for adding a Factory.

- [ ] **Step 1: Write the repository guide**

Document the five entities, their relationships, the engineering-to-operations feedback loop, the directory layout, and a quick start that points to the Media Factory example.

- [ ] **Step 2: Add contribution rules**

Require explicit contracts, stable IDs, semantic versions, and acceptance criteria before a production definition is merged.

- [ ] **Step 3: Add ignored local files**

Ignore Python bytecode, virtual environments, environment files, coverage output, and generated run records.

### Task 2: Add contracts and a Media Factory reference implementation

**Files:**
- Create: `schemas/{factory,line,stage,skill,artifact}.schema.json`
- Create: `factories/media/factory.yaml`
- Create: `factories/media/lines/newsletter-to-video.yaml`
- Create: `factories/media/stages/{content.extract,narrative.design,storyboard.design}.yaml`
- Create: `skills/media/visual.storytelling/SKILL.md`
- Create: `artifacts/{newsletter,content-brief,narrative,storyboard,video}/artifact.yaml`

**Interfaces:**
- Consumes: YAML production definitions and JSON Schema contracts.
- Produces: A traceable example where a Line references Stage IDs and Stages reference Artifact and Skill IDs.

- [ ] **Step 1: Define JSON Schema contracts**

Create a schema for each Core Domain entity. Require identifiers, semantic versions, declared inputs and outputs where the entity needs them, and acceptance criteria for Stages.

- [ ] **Step 2: Define the Media Factory**

Create `media` with `newsletter`, `video`, `thumbnail`, and `subtitles` as declared outputs. Add a `newsletter-to-video` Line and its initial Stages.

- [ ] **Step 3: Define reusable contracts and a Skill**

Add artifact contracts for the inputs and outputs in the example and an instructional `visual.storytelling` Skill.

### Task 3: Validate repository links

**Files:**
- Create: `scripts/validate_definitions.py`
- Create: `tests/test_definitions.py`

**Interfaces:**
- Consumes: `factories/**/*.yaml`, `artifacts/**/artifact.yaml`, and `skills/**/skill.yaml` when present.
- Produces: Exit code 0 when every reference resolves and every Stage has inputs, outputs, and acceptance criteria; exit code 1 with a diagnostic otherwise.

- [ ] **Step 1: Write a failing link-validation test**

```python
def test_media_factory_definitions_are_connected() -> None:
    result = subprocess.run([sys.executable, "scripts/validate_definitions.py"], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
```

- [ ] **Step 2: Implement the validator**

Use the Python standard library to parse the restricted YAML subset used by the sample. General YAML features are outside the repository definition format.

- [ ] **Step 3: Run validation**

Run: `python -m unittest discover -s tests -v`

Expected: `OK`.
