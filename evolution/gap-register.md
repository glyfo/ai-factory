# Architectural gap register

Status: introduced in 0.7.5, scopes added in 0.7.6. Identifiers, evidence and statuses are unchanged. Each entry records a limitation found while formalizing the [Web Factory](../reference/use-cases/web.md). The entries are documentation, not a core schema. Values are single lines because the repository YAML subset has no block scalars. A test checks that every entry parses, uses the allowed scope, category and status, and that every scenario refers to an existing gap.

Scope is the part of the architecture a finding affects: Factory Definition, Factory Operations, Factory Business Output, Conformance Framework, Reference Use Case, Runtime Implementation or Documentation. A finding is placed in Reference Use Case, and not in the core, when the evidence shows a domain-specific requirement. Placing a finding in Factory Definition, Factory Operations or Factory Business Output needs evidence from a definition in this repository.

Category is the original classification of the 0.7.5 register and is kept with the historical evidence: Definition, Artifact Contract, Operations, Validation, Documentation, Runtime, Business Model.

Statuses: Candidate, Confirmed, Resolved by existing specification, Resolved through documentation, Resolved through domain contracts, Deferred to Operations or runtime, Accepted for architectural evolution, Rejected.

A candidate is not a confirmed limitation. A gap is Confirmed only when a definition in this repository cannot be represented without the workaround shown.

| Gap | Title | Scope | Category | Status | Target |
| --- | --- | --- | --- | --- | --- |
| [GAP-001](#gap-001) | A Line cannot take optional or heterogeneous inputs | Factory Definition | Definition | Confirmed | 0.8.0 |
| [GAP-002](#gap-002) | Collections and per-element production are not representable | Factory Definition | Definition | Confirmed | 0.8.0 |
| [GAP-003](#gap-003) | Selecting one item of a report to start another Run | Factory Operations | Operations | Deferred to Operations or runtime | 0.8.0 |
| [GAP-004](#gap-004) | Stable identity of an asset across Runs | Factory Business Output | Artifact Contract | Resolved through domain contracts | 0.7.5 |
| [GAP-005](#gap-005) | No-change completion and conditional production | Factory Definition | Definition | Resolved through documentation | 0.7.5 |
| [GAP-006](#gap-006) | Concurrent Runs from one baseline | Factory Operations | Operations | Deferred to Operations or runtime | 0.8.0 |
| [GAP-007](#gap-007) | One acceptance mapping for technical, business and outcome evaluation | Factory Business Output | Definition | Candidate | 0.8.0 |
| [GAP-008](#gap-008) | Human gate roles exist only as prose | Factory Definition | Definition | Candidate | 0.8.0 |
| [GAP-009](#gap-009) | External observations and delayed outcomes | Factory Business Output | Runtime | Resolved by existing specification | 0.7.5 |
| [GAP-010](#gap-010) | Activation triggers are not in the definition | Factory Operations | Operations | Deferred to Operations or runtime | 0.8.0 |
| [GAP-011](#gap-011) | Line inputs do not say who provides them | Conformance Framework | Validation | Candidate | 0.8.0 |
| [GAP-012](#gap-012) | No lifecycle state for retired assets | Reference Use Case | Artifact Contract | Resolved through domain contracts | 0.7.5 |
| [GAP-013](#gap-013) | Publication failure and partial external effects | Runtime Implementation | Runtime | Deferred to Operations or runtime | 0.8.0 |
| [GAP-014](#gap-014) | Scenarios that need execution cannot be validated here | Conformance Framework | Runtime | Deferred to Operations or runtime | 0.8.0 |
| [GAP-015](#gap-015) | A scheduling and event language in definitions | Factory Operations | Operations | Rejected | none |
| [GAP-016](#gap-016) | Operations requirements have no conformance suite | Conformance Framework | Validation | Candidate | 0.8.0 |
| [GAP-017](#gap-017) | One version couples the specification and the Reference Factories | Conformance Framework | Documentation | Candidate | 1.0.0 |

## GAP-001

```yaml
gap_id: GAP-001
title: A Line cannot take optional or heterogeneous inputs
use_case: web
scenario: WEB-02
category: Definition
scope: Factory Definition
status: Confirmed
requirement: A change Run needs different supporting material by kind of change: updated facts, a knowledge asset, an evidence asset or a new position.
existing_rule: Specification section 2 and 3: every Stage input has exactly one provider and every Line input is consumed. There are no optional inputs and no input that accepts one of several types.
observed_limitation: A Line cannot declare an input that is present in some Runs and absent in others, or one that may be one of several Artifact types.
evidence: reference/factories/web/lines/presence-evolution.yaml uses the composite change-material, consumed by change.plan, change.apply and claims.check. Scenarios WEB-02, 03, 04, 05, 09, 10, 11, 12 depend on it.
workaround: Operations assembles change-material, a composite Artifact that references each item by identity. The typed contract and provenance of every item then live inside one composite instead of being checked individually.
proposed_resolution: Evaluate optional inputs, or an input that accepts one of several declared Artifact types. Decide after a second use case shows the same need.
target_version: 0.8.0
```

## GAP-002

```yaml
gap_id: GAP-002
title: Collections and per-element production are not representable
use_case: web
scenario: WEB-11
category: Definition
scope: Factory Definition
status: Confirmed
requirement: Consolidating or migrating many assets needs one production per asset, with independent attempts and a collected result.
existing_rule: Specification section 7: cardinality is deferred. A Stage consumes and produces single Artifacts.
observed_limitation: Variable collections of independently produced assets cannot be expressed. Each Run produces one asset.
evidence: knowledge-production produces one knowledge-asset per Run. WEB-11 and WEB-22 must treat a whole inventory as one composite change in presence-evolution.
workaround: Use one Run per asset, or a composite Artifact such as the presence-baseline inventory. Retries and acceptance then apply to the whole composite.
proposed_resolution: Adopt the cardinality draft in the specification, restricted to the case the Media use case also needs, after that use case is formalized.
target_version: 0.8.0
```

## GAP-003

```yaml
gap_id: GAP-003
title: Selecting one item of a report to start another Run
use_case: web
scenario: WEB-04
category: Operations
scope: Factory Operations
status: Deferred to Operations or runtime
requirement: A knowledge opportunity or a change request comes from one item of an opportunity report or a set of improvement proposals.
existing_rule: Artifacts are exchanged whole. Lines declare inputs, and Operations creates Runs.
observed_limitation: No definition expresses that a Run input is one element of another Artifact.
evidence: knowledge-production takes knowledge-opportunity, and presence-evolution takes change-request. Both come from improvement-proposals or market-opportunity-report.
workaround: Operations materializes the input as a new Artifact instance from the selected item, as an authorized request.
proposed_resolution: Keep it in the Operations contract. Revisit if cardinality is adopted.
target_version: 0.8.0
```

## GAP-004

```yaml
gap_id: GAP-004
title: Stable identity of an asset across Runs
use_case: web
scenario: WEB-10
category: Artifact Contract
scope: Factory Business Output
status: Resolved through domain contracts
requirement: The same page, article or evidence must keep its identity across revisions and releases.
existing_rule: Specification section 3: a Line cannot receive and produce the same Artifact type.
observed_limitation: The definition has no rule that an instance keeps its identity when a later Run produces a new version of it.
evidence: presence-baseline and presence-release are distinct contracts. Identity and version fields live in knowledge-asset, evidence-asset, release-candidate and presence-release.
workaround: Domain contracts carry asset identities and versions. Operations materializes the baseline from the latest release. The two Artifacts differ in meaning, so this is not a renaming.
proposed_resolution: Document the baseline and release pattern in the use case standard.
target_version: 0.7.5
```

## GAP-005

```yaml
gap_id: GAP-005
title: No-change completion and conditional production
use_case: web
scenario: WEB-13
category: Definition
scope: Factory Definition
status: Resolved through documentation
requirement: An assessment that finds nothing to do must end as done without producing changes.
existing_rule: Every Stage in a Line always runs. There is no conditional execution in the definition.
observed_limitation: A Line cannot skip its production Stages when there is nothing to change.
evidence: presence-assessment is its own Line and its proposals can be empty. presence-evolution runs only when Operations creates it.
workaround: Separate assessment from change. Operations creates a change Run only when there are proposals.
proposed_resolution: Document the pattern. Do not add conditional execution until a Line needs it inside one production.
target_version: 0.7.5
```

## GAP-006

```yaml
gap_id: GAP-006
title: Concurrent Runs from one baseline
use_case: web
scenario: WEB-16
category: Operations
scope: Factory Operations
status: Deferred to Operations or runtime
requirement: Two changes built on the same baseline must not both be published silently.
existing_rule: Operations records Runs and Artifact instances. The definition has no notion of a current release.
observed_limitation: The definition can state a precondition but cannot detect that it has been violated.
evidence: change.candidate.assemble records the baseline and release.publish states the precondition in baseline-current.
workaround: Operations tracks the current release and refuses a publication whose baseline is stale.
proposed_resolution: Add the precondition to the Operations contract.
target_version: 0.8.0
```

## GAP-007

```yaml
gap_id: GAP-007
title: One acceptance mapping for technical, business and outcome evaluation
use_case: web
scenario: WEB-17
category: Definition
scope: Factory Business Output
status: Candidate
requirement: Technical acceptance, business acceptance and observed outcomes need to be told apart.
existing_rule: spec/stage-contract.md: acceptance is a mapping of id to sentence. Verification is a proposed extension.
observed_limitation: Criteria carry no category, so a tool cannot tell a measured technical check from a business judgment.
evidence: The Web Factory uses separate Artifacts and Stages: technical-report, business-approval and outcome-evaluation.
workaround: Separate Stages and Artifacts per kind of evaluation, as the Web Factory does.
proposed_resolution: Compare with the proposed verification mapping after a second use case.
target_version: 0.8.0
```

## GAP-008

```yaml
gap_id: GAP-008
title: Human gate roles exist only as prose
use_case: web
scenario: WEB-21
category: Definition
scope: Factory Definition
status: Candidate
requirement: A gate must name which role may decide, for example a business owner, an editor or a rights holder.
existing_rule: execution.executor human marks a gate. The role is not a field.
observed_limitation: Roles appear only in acceptance sentences such as the decision and the reviewing role are recorded.
evidence: Eight human gates in reference/factories/web/stages, for example positioning.approve, evidence.authorize and release.approve.
workaround: Describe the role in the acceptance sentence and in the use case.
proposed_resolution: Consider a role field only if Operations needs to route gates by role.
target_version: 0.8.0
```

## GAP-009

```yaml
gap_id: GAP-009
title: External observations and delayed outcomes
use_case: web
scenario: WEB-14
category: Runtime
scope: Factory Business Output
status: Resolved by existing specification
requirement: Observed market results must reach a later production.
existing_rule: Line input Artifacts. Operations records instances.
observed_limitation: None in the definition. Collecting observations is a runtime concern.
evidence: presence-assessment takes outcome-observation. demand-development takes outcome-evaluation.
workaround: A later Run receives the observation as a Line input that refers to the earlier release.
proposed_resolution: None.
target_version: 0.7.5
```

## GAP-010

```yaml
gap_id: GAP-010
title: Activation triggers are not in the definition
use_case: web
scenario: WEB-10
category: Operations
scope: Factory Operations
status: Deferred to Operations or runtime
requirement: Events, schedules and requests start Runs: new capability, completed project, expiry, technical issue.
existing_rule: Factory Operations creates Runs. Definitions describe production.
observed_limitation: The trigger table of the use case is documentation only.
evidence: The trigger to Line table in reference/use-cases/web.md.
workaround: Operations owns triggers. Lines stay finite.
proposed_resolution: None in the core.
target_version: 0.8.0
```

## GAP-011

```yaml
gap_id: GAP-011
title: Line inputs do not say who provides them
use_case: web
scenario: WEB-01
category: Validation
scope: Conformance Framework
status: Candidate
requirement: A reader and a validator need to tell an external input from an Artifact that another Line delivers.
existing_rule: Line input_artifacts is a list of Artifact ids.
observed_limitation: market-opportunity-report is delivered by one Line and consumed by two others, while business-strategy comes from outside. The definition does not distinguish them.
evidence: reference/factories/web/lines. Five of the Line inputs are delivered by another Line.
workaround: Document the provider of each Line input in the use case.
proposed_resolution: Consider a cross-Line report in the validator, without a new field.
target_version: 0.8.0
```

## GAP-012

```yaml
gap_id: GAP-012
title: No lifecycle state for retired assets
use_case: web
scenario: WEB-12
category: Artifact Contract
scope: Reference Use Case
status: Resolved through domain contracts
requirement: Retired assets must keep their history and leave a tombstone or redirect.
existing_rule: Definitions have no lifecycle state.
observed_limitation: None in the definition. State belongs to Artifact instances.
evidence: change.apply.retirement-safe and the change-plan kind.
workaround: The change-plan names the retired assets and the build keeps a tombstone and a history reference.
proposed_resolution: None.
target_version: 0.7.5
```

## GAP-013

```yaml
gap_id: GAP-013
title: Publication failure and partial external effects
use_case: web
scenario: WEB-18
category: Runtime
scope: Runtime Implementation
status: Deferred to Operations or runtime
requirement: A failed publication must leave the previous release in place.
existing_rule: Operations decides retries and failure.
observed_limitation: The definition cannot model partial effects on an external system.
evidence: release.publish.rollback-available and publication-record.rollback_reference.
workaround: The publication record keeps the restore reference, and Operations performs the restore.
proposed_resolution: Specify the restore step in the Operations contract.
target_version: 0.8.0
```

## GAP-014

```yaml
gap_id: GAP-014
title: Scenarios that need execution cannot be validated here
use_case: web
scenario: WEB-16
category: Runtime
scope: Conformance Framework
status: Deferred to Operations or runtime
requirement: Concurrency, failure and delayed outcomes require executing Runs.
existing_rule: The repository contains no runtime.
observed_limitation: Only representability can be checked statically.
evidence: WEB-14, WEB-16 and WEB-18 are classified outcome-evaluation or runtime-integration and are not counted as executed.
workaround: Report them as not executed.
proposed_resolution: Provide scenario fixtures to a runtime implementation.
target_version: 0.8.0
```

## GAP-015

```yaml
gap_id: GAP-015
title: A scheduling and event language in definitions
use_case: web
scenario: WEB-10
category: Operations
scope: Factory Operations
status: Rejected
requirement: Run activation by schedule or event.
existing_rule: Definition and Operations are separate.
observed_limitation: Adding triggers to Lines would make a definition describe execution.
evidence: The Web Factory needs eight triggers and none changed a Line.
workaround: Keep triggers in Operations.
proposed_resolution: Rejected: no use case needs it in the definition.
target_version: none
```

## GAP-016

```yaml
gap_id: GAP-016
title: Operations requirements have no conformance suite
use_case: web
scenario: WEB-16
category: Validation
scope: Conformance Framework
status: Candidate
requirement: An engine must be able to show that it meets the Operations contract.
existing_rule: CONF-003 says no engine is verified in this repository.
observed_limitation: Annex A verifies 11 requirements only by implementation, and nothing executable checks them.
evidence: OPS-001 to OPS-006, OPS-008, OPS-009, OPS-011, OPS-012 and CONF-003 are marked implementation in Annex A.
workaround: Report the Runtime integration level as not executed.
proposed_resolution: An engine conformance suite in conformance/ made of Run fixtures and expected Operations records, one or more per OPS requirement, that an external engine runs and reports against. Core still contains no engine.
target_version: 0.8.0
```

## GAP-017

```yaml
gap_id: GAP-017
title: One version couples the specification and the Reference Factories
use_case: web
scenario: WEB-01
category: Documentation
scope: Conformance Framework
status: Candidate
requirement: An engine must be able to declare conformance to a stable version of Core.
existing_rule: VER-001 and ADR-014 give the repository one version.
observed_limitation: A change to a Reference Factory or a scenario changes the version of the specification.
evidence: VER-004 makes every documentation or definition change a version bump of the whole repository, including the specification.
workaround: Keep one version until an engine exists.
proposed_resolution: Decide before 1.0.0 whether the specification keeps its own version and Reference Factories declare the Core version they conform to.
target_version: 1.0.0
```

