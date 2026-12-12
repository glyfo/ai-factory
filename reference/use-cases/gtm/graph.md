# GTM Factory graphs

The production graph of every Line, inferred from the Artifacts each Stage consumes and produces. This is the part of the output of `python3 conformance/validate_definitions.py --graph` that belongs to this Factory, and a test keeps them equal.

```text
brand-development 1.0.0
  brand.platform.define  <- positioning-statement, business-model, business-strategy
  brand.identity.design  <- brand.platform.define
  brand.approve          <- brand.platform.define, brand.identity.design
market-intelligence 1.0.0
  market.analyze        <- market-signal, business-strategy
  opportunity.identify  <- market.analyze, business-strategy
positioning-definition 2.0.0
  positioning.define   <- business-strategy, business-model, market-opportunity-report
  positioning.approve  <- positioning.define
```
