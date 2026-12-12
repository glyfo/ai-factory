# Business Factory graphs

The production graph of every Line, inferred from the Artifacts each Stage consumes and produces. This is the part of the output of `python3 conformance/validate_definitions.py --graph` that belongs to this Factory, and a test keeps them equal.

```text
company-definition 1.0.0
  brief.structure       <- company-brief
  assumptions.identify  <- brief.structure
  company.confirm       <- brief.structure, assumptions.identify
company-revision 1.0.0
  revision.draft        <- company-baseline, company-evidence
  assumptions.identify  <- revision.draft
  company.confirm       <- revision.draft, assumptions.identify
```
