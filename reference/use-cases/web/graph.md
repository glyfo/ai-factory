# Web Factory graphs

The production graph of every Line, inferred from the Artifacts each Stage consumes and produces. This is the output of `python3 conformance/validate_definitions.py --graph`, and a test keeps it equal.

```text
demand-development 1.0.0
  demand.segment  <- market-opportunity-report, business-strategy
  demand.plan     <- demand.segment, outcome-evaluation
  demand.review   <- demand.plan
evidence-production 1.0.0
  evidence.extract    <- business-activity-record
  evidence.verify     <- evidence.extract, business-activity-record
  evidence.authorize  <- evidence.extract, evidence-authorization
  evidence.compose    <- evidence.extract, evidence.verify, evidence.authorize, brand-profile
  evidence.review     <- evidence.authorize, evidence.compose
  evidence.package    <- evidence.verify, evidence.authorize, evidence.compose, evidence.review
knowledge-production 1.0.0
  knowledge.research  <- knowledge-opportunity, knowledge-inventory
  knowledge.plan      <- knowledge.research, knowledge-opportunity, business-strategy
  knowledge.write     <- knowledge.research, knowledge.plan, brand-profile
  knowledge.verify    <- knowledge.research, knowledge.write, knowledge-inventory
  knowledge.approve   <- knowledge.plan, knowledge.write, knowledge.verify
  knowledge.package   <- knowledge.write, knowledge.verify, knowledge.approve
market-intelligence 1.0.0
  market.analyze        <- market-signal, business-strategy
  opportunity.identify  <- market.analyze, business-strategy
positioning-definition 1.0.0
  positioning.define   <- business-strategy, market-opportunity-report
  positioning.approve  <- positioning.define
presence-assessment 1.0.0
  presence.assess          <- presence-baseline, business-strategy
  agentic.assess           <- presence-baseline
  outcomes.evaluate        <- presence-baseline, outcome-observation, business-strategy
  authority.gaps.identify  <- presence.assess, outcomes.evaluate, presence-baseline, business-strategy
  improvements.propose     <- presence.assess, agentic.assess, outcomes.evaluate, authority.gaps.identify
presence-development 1.0.0
  claims.register     <- positioning-statement, capability-profile
  presence.plan       <- claims.register, positioning-statement, capability-profile, brand-profile
  presence.write      <- claims.register, presence.plan, brand-profile
  presence.design     <- presence.plan, brand-profile
  presence.build      <- presence.plan, presence.write, presence.design
  presence.test       <- presence.plan, presence.build
  presence.review     <- claims.register, presence.build, presence.test, positioning-statement
  candidate.assemble  <- presence.build, presence.test, presence.review
presence-evolution 1.0.0
  change.plan                <- change-request, change-material, presence-baseline
  change.apply               <- change.plan, change-material, presence-baseline, brand-profile
  claims.check               <- change.apply, change-material
  change.test                <- change.plan, change.apply, presence-baseline
  change.review              <- change.plan, change.apply, claims.check, change.test
  change.candidate.assemble  <- change.plan, change.apply, change.test, change.review, presence-baseline
presence-publication 1.0.0
  release.approve  <- release-candidate
  release.publish  <- release.approve, release-candidate, publication-target
  release.verify   <- release.publish, release-candidate
  release.record   <- release.publish, release.verify, release-candidate
```
