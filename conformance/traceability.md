# Requirement traceability

Status: part of the conformance framework, not of the Core Specification. For each requirement of the [Core Specification](../spec/specification.md) it says how it is verified: the name of a test, `implementation` for a requirement that only an engine can meet, or `review` for one that is checked by reading. A test checks that every requirement is listed once and that every test named here exists.

Retired identifiers are never reused, so numbers have gaps.

## Factory Definition model

| ID | Verified by |
| --- | --- |
| DEF-001 | `test_the_business_output_model_adds_no_entity_field_or_rule` |
| DEF-002 | `test_validator_rejects_a_duplicate_id`, `test_validator_rejects_an_id_that_breaks_its_pattern` |
| DEF-003 | `test_validator_rejects_an_invalid_version` |
| DEF-004 | `test_fixture_validates` |
| DEF-005 | review |
| DEF-006 | `test_validator_rejects_a_definition_without_a_name_or_with_a_name_that_is_too_long` |
| DEF-010 | `test_validator_rejects_a_missing_stage_objective`, `test_validator_rejects_removed_stage_fields` |
| DEF-011 | `test_validator_rejects_an_invalid_acceptance_mapping` |
| DEF-012 | review |
| DEF-013 | `test_validator_rejects_an_unknown_executor` |
| DEF-014 | `test_validator_rejects_an_executor_that_conflicts_with_deterministic_mode` |
| DEF-015 | review |
| DEF-016 | review |
| DEF-017 | implementation |
| DEF-020 | `test_fixture_line_declares_its_inputs_outputs_and_stages` |
| DEF-021 | `test_graph_prints_the_inferred_production_graph` |
| DEF-022 | `test_validator_rejects_a_line_that_receives_and_produces_one_artifact_type` |
| DEF-030 | `test_every_factory_directory_validates_with_no_exception` |
| DEF-031 | `test_validator_rejects_a_factory_output_no_line_produces`, `test_validator_rejects_an_undeclared_line_output` |
| DEF-040 | `test_validator_rejects_a_missing_skill_entrypoint` |
| DEF-041 | `test_validator_rejects_a_skill_that_declares_artifacts_or_acceptance` |
| DEF-042 | `test_validator_rejects_a_skill_that_shares_a_stage_id` |
| DEF-050 | `test_validator_rejects_an_artifact_without_a_contract` |
| DEF-051 | `test_an_artifact_contract_is_valid_on_its_own_without_a_factory_or_a_stage`, `test_validator_rejects_a_skill_no_stage_uses_and_accepts_an_artifact_no_stage_uses` |

## Validation rules

| ID | Verified by |
| --- | --- |
| VAL-001 | `test_validator_rejects_removed_stage_fields` |
| VAL-002 | `test_validator_rejects_an_unknown_stage_in_a_line` |
| VAL-003 | `test_validator_rejects_a_stage_input_without_an_upstream_producer` |
| VAL-004 | `test_validator_rejects_an_input_with_two_providers` |
| VAL-005 | `test_validator_rejects_a_stage_cycle` |
| VAL-006 | `test_validator_rejects_an_unconsumed_line_input` |
| VAL-007 | `test_validator_rejects_a_line_output_no_stage_produces` |
| VAL-008 | `test_validator_rejects_a_factory_output_no_line_produces` |
| VAL-009 | `test_validator_rejects_an_undeclared_line_output` |
| VAL-010 | `test_validator_rejects_a_stage_no_line_uses` |
| VAL-013 | `test_validator_rejects_a_missing_skill_entrypoint` |
| VAL-014 | `test_validator_rejects_a_line_its_factory_does_not_list` |
| VAL-015 | `test_validator_rejects_a_stage_outside_a_factory_directory` |
| VAL-016 | `test_validator_rejects_a_skill_no_stage_uses_and_accepts_an_artifact_no_stage_uses` |

## Factory Operations contract

| ID | Verified by |
| --- | --- |
| OPS-001 | implementation |
| OPS-002 | implementation |
| OPS-003 | implementation |
| OPS-004 | implementation |
| OPS-005 | implementation |
| OPS-006 | implementation |
| OPS-007 | `test_operations_examples_conform_to_their_schemas`, `test_the_four_origins_are_represented_and_the_other_forms_are_rejected` |
| OPS-008 | implementation |
| OPS-009 | implementation |
| OPS-010 | `test_operations_examples_conform_to_their_schemas`, `test_evidence_targets_an_attempt_or_an_artifact_and_never_a_person` |
| OPS-011 | implementation |
| OPS-012 | implementation |
| OPS-013 | `test_operations_examples_conform_to_their_schemas`, `test_the_record_schemas_accept_valid_records_and_reject_invalid_ones`, `test_an_unknown_cost_is_absent_and_never_zero`, `test_every_status_of_the_lifecycle_is_accepted_and_nothing_else`, `test_a_run_without_its_definition_digest_is_rejected` |
| OPS-014 | implementation |
| OPS-015 | implementation |

## Artifact package

AI Factory Core holds no implementation of the package format. A requirement marked `implementation` is verified by a tool that reads packages, and no such tool is in this repository.

| ID | Verified by |
| --- | --- |
| PKG-001 | `test_every_example_package_is_consistent_with_its_working_directory_and_the_format` |
| PKG-002 | `test_every_example_package_is_consistent_with_its_working_directory_and_the_format` |
| PKG-003 | `test_every_example_package_is_consistent_with_its_working_directory_and_the_format` |
| PKG-004 | `test_every_example_package_is_consistent_with_its_working_directory_and_the_format` |
| PKG-005 | implementation |
| PKG-006 | `test_an_example_that_a_reference_factory_owns_carries_exactly_the_contract_of_that_factory` |
| PKG-007 | implementation |
| PKG-008 | implementation |
| PKG-009 | implementation |
| PKG-010 | implementation |
| PKG-011 | implementation |
| PKG-012 | implementation |
| PKG-013 | `test_the_four_origins_are_represented_and_the_other_forms_are_rejected` |
| PKG-014 | implementation |

## Factory Business Output

| ID | Verified by |
| --- | --- |
| BIZ-001 | `test_the_business_output_model_adds_no_entity_field_or_rule` |
| BIZ-003 | review |

## Conformance

| ID | Verified by |
| --- | --- |
| CONF-001 | `test_the_repository_validates` |
| CONF-003 | implementation |

## Repository checks

The validator and the tests also check rules that belong to this repository and not to the specification.

| Check | Verified by |
| --- | --- |
| The version agrees across `VERSION`, `README.md`, `CHANGELOG.md` and the specification. | `test_validator_rejects_a_version_that_disagrees_across_files` |
| Every Factory is a complete use case. | `test_every_factory_has_its_document_graph_and_scenarios` |
| Generated metrics equal the definitions and the tests. | `test_generated_blocks_equal_the_computed_ones` |
| Each Factory validates on its own, and a broken Factory does not stop another one. | `test_a_factory_validates_on_its_own_with_the_definitions_it_uses`, `test_a_broken_factory_does_not_stop_another_factory_from_validating`, `test_an_unknown_factory_is_reported` |
| The entry fields that a contract declares agree with its required fields. | `test_declared_entry_fields_agree_with_the_required_fields` |
| Every example package is consistent with its working directory and with the format, and the examples cover every kind of content and origin. | `test_every_example_package_is_consistent_with_its_working_directory_and_the_format`, `test_the_examples_cover_every_kind_of_content_and_every_origin` |
| An example made by one Factory is an input of a Line of another Factory. | `test_an_example_made_by_one_factory_is_an_input_of_a_line_of_another_factory` |
| The schema subset of the validator supports the value keywords and the combinators. | `test_the_schema_subset_supports_integer_minimum_and_oneof`, `test_the_schema_subset_supports_the_value_keywords_and_the_combinators` |
| The graph can be limited to one Factory. | `test_the_graph_can_be_limited_to_one_factory` |
| The consumers report gives the owner, the producers and the consumers of an Artifact. | `test_the_consumers_report_names_the_owner_the_producers_and_the_consumers`, `test_the_owner_is_undecided_when_several_factories_consume_an_artifact_and_none_produces_it` |
