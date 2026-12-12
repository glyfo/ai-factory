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
| DEF-010 | `test_validator_rejects_a_missing_stage_objective`, `test_validator_rejects_removed_stage_fields` |
| DEF-011 | `test_validator_rejects_an_invalid_acceptance_mapping` |
| DEF-012 | review |
| DEF-013 | `test_validator_rejects_an_unknown_executor` |
| DEF-014 | `test_validator_rejects_an_executor_that_conflicts_with_deterministic_mode` |
| DEF-015 | review |
| DEF-016 | review |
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
| OPS-010 | `test_operations_examples_conform_to_their_schemas` |
| OPS-011 | implementation |
| OPS-012 | implementation |

## Artifact package

| ID | Verified by |
| --- | --- |
| PKG-001 | `test_a_package_is_a_zip_that_starts_with_the_mimetype_and_a_working_directory_round_trips` |
| PKG-002 | `test_the_package_layer_rejects_a_broken_layout` |
| PKG-003 | `test_the_package_layer_rejects_a_broken_layout` |
| PKG-004 | `test_the_integrity_layer_detects_every_change_to_the_content`, `test_the_manifest_is_not_hashed_and_the_inventory_has_no_circular_dependency` |
| PKG-005 | `test_the_content_digest_changes_only_when_the_content_changes` |
| PKG-006 | `test_the_definition_layer_requires_the_contract_the_manifest_names`, `test_an_example_that_a_reference_factory_owns_carries_exactly_the_contract_of_that_factory` |
| PKG-007 | `test_packing_unchanged_content_twice_gives_identical_bytes_and_the_same_content_digest` |
| PKG-008 | `test_packing_unchanged_content_twice_gives_identical_bytes_and_the_same_content_digest`, `test_unsupported_compression_and_encryption_are_rejected` |
| PKG-009 | `test_unsafe_entry_names_are_rejected`, `test_duplicate_entries_are_rejected_including_ones_that_differ_only_in_case`, `test_symbolic_links_are_rejected_in_an_archive_and_in_a_directory` |
| PKG-010 | `test_a_decompression_bomb_and_oversized_or_numerous_entries_are_rejected` |
| PKG-011 | `test_inspecting_validating_and_unpacking_never_executes_content`, `test_unpacking_refuses_a_package_that_fails_and_a_target_that_is_not_empty` |
| PKG-012 | `test_a_valid_package_passes_every_layer_and_says_what_it_did_not_evaluate`, `test_a_package_failure_leaves_the_other_layers_not_evaluated`, `test_the_content_layer_checks_format_structure_and_schema` |
| PKG-013 | `test_provenance_that_is_not_declared_stays_unknown_and_is_never_invented`, `test_a_package_that_declares_a_malformed_origin_fails_the_provenance_layer` |
| PKG-014 | `test_a_valid_package_is_not_an_accepted_artifact_until_a_consumer_decides`, `test_a_consumer_does_not_trust_validation_the_package_declares_about_itself`, `test_one_package_is_produced_by_one_factory_and_consumed_by_another_through_its_contract` |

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
| Every example package equals its working directory, validates in every layer and covers every kind of content and origin. | `test_every_example_package_equals_its_working_directory_and_validates_in_every_layer`, `test_the_examples_cover_every_kind_of_content_and_every_origin` |
| The producer of a package is not needed to consume it. | `test_the_producer_is_not_needed_for_the_package_to_be_consumed` |
| The schema subset of the validator supports integers, minimums and alternatives. | `test_the_schema_subset_supports_integer_minimum_and_oneof`, `test_the_schema_subset_supports_the_value_keywords_and_the_combinators` |
| The command line of the package tool reports with exit codes. | `test_the_command_line_reports_failure_and_acceptance_with_exit_codes` |
| Binary and composite content, unevaluated schema keywords and untrusted evidence are reported. | `test_binary_and_composite_content_is_supported_without_a_structure_check`, `test_schema_keywords_the_tool_does_not_evaluate_are_reported_and_never_passed_silently`, `test_evidence_inside_a_package_is_reported_and_not_trusted` |
| The graph can be limited to one Factory. | `test_the_graph_can_be_limited_to_one_factory` |
| The consumers report gives the owner, the producers and the consumers of an Artifact. | `test_the_consumers_report_names_the_owner_the_producers_and_the_consumers`, `test_the_owner_is_undecided_when_several_factories_consume_an_artifact_and_none_produces_it` |
