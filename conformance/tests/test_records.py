"""Valid and invalid Operations records, checked against the record schemas (OPS-013)."""

from __future__ import annotations

import copy
import json
import unittest

from support import ROOT, VALIDATOR


def schema(name: str) -> dict:
    return json.loads((ROOT / "spec" / "schemas" / f"{name}.schema.json").read_text(encoding="utf-8"))


RUN = {
    "id": "run-1", "factory": "example", "factory_version": "1.0.0", "line": "document-to-package", "line_version": "1.0.0",
    "status": "running", "wait_reason": "plan_approval", "definition_digest": "a" * 64, "inputs": ["brief-1"], "started_at": "2026-12-03T11:00:00Z",
}
STAGE = {"run": "run-1", "stage": "plan.design", "stage_version": "1.0.0", "status": "running", "attempts": 1}
ATTEMPT = {
    "run": "run-1", "stage": "plan.design", "number": 1, "outcome": "accepted", "inputs": ["brief-1"], "outputs": ["plan-1"],
    "started_at": "2026-12-03T11:05:00Z",
    "executors": [
        {"executor": "logic", "result": "not_covered"},
        {"executor": "agent", "result": "review", "confidence": 0.64, "skills": ["outline.structure"]},
        {"executor": "human", "result": "approve", "role": "editor", "reason": "reads well"},
    ],
    "criteria": [{"id": "plan-covers-sections", "passed": True, "source": "deterministic"}],
    "cost": {"amount": 0.12, "currency": "USD"}, "tokens": {"input": 1200, "output": 300},
}


EVIDENCE = {"id": "feedback-1", "attempt": {"run": "run-1", "stage": "plan.design", "number": 2}, "kind": "human_feedback", "recorded_at": "2026-12-03T12:00:00Z",
    "rating": {"value": 3, "scale": "1-5"}, "author": "editor", "source": "human", "comment": "misses a section"}


def errors_for(name: str, record: dict) -> list[str]:
    errors: list[str] = []
    VALIDATOR.validate_value(record, schema(name), name, errors)
    return errors


def changed(record: dict, path: list, value: object = None, remove: bool = False) -> dict:
    copy_of = copy.deepcopy(record)
    target = copy_of
    for key in path[:-1]:
        target = target[key]
    if remove:
        del target[path[-1]]
    else:
        target[path[-1]] = value
    return copy_of


class RecordSchemaTests(unittest.TestCase):
    def test_the_record_schemas_accept_valid_records_and_reject_invalid_ones(self) -> None:
        for name, record in (("run", RUN), ("stage-execution", STAGE), ("attempt", ATTEMPT)):
            self.assertEqual(errors_for(name, record), [], name)
        invalid = {
            "run": [
                changed(RUN, ["status"], "waiting"),
                changed(RUN, ["status"], "awaiting_approval"),
                changed(RUN, ["started_at"], "yesterday"),
                changed(RUN, ["line_version"], "1"),
                changed(RUN, ["definition_digest"], "abc"),
                changed(RUN, ["inputs"], remove=True),
                changed(RUN, ["wait_reason"], ""),
                changed(RUN, ["cost"], {"amount": -1, "currency": "USD"}),
                changed(RUN, ["extra"], 1),
            ],
            "stage-execution": [
                changed(STAGE, ["status"], "blocked"),
                changed(STAGE, ["attempts"], -1),
                changed(STAGE, ["attempts"], "1"),
                changed(STAGE, ["stage_version"], remove=True),
            ],
            "attempt": [
                changed(ATTEMPT, ["number"], 0),
                changed(ATTEMPT, ["outcome"], "blocked"),
                changed(ATTEMPT, ["executors"], []),
                changed(ATTEMPT, ["executors", 0, "confidence"], 0.5),
                changed(ATTEMPT, ["executors", 1, "confidence"], 1.5),
                changed(ATTEMPT, ["executors", 1, "role"], "editor"),
                changed(ATTEMPT, ["executors", 2, "role"], remove=True),
                changed(ATTEMPT, ["executors", 0, "executor"], "robot"),
                changed(ATTEMPT, ["criteria", 0, "source"], "guess"),
                changed(ATTEMPT, ["criteria", 0, "passed"], "yes"),
                changed(ATTEMPT, ["tokens"], {"input": 1}),
                changed(ATTEMPT, ["inputs"], remove=True),
            ],
        }
        for name, records in invalid.items():
            for record in records:
                self.assertTrue(errors_for(name, record), (name, record))

    def test_a_run_without_its_definition_digest_is_rejected(self) -> None:
        self.assertTrue(errors_for("run", changed(RUN, ["definition_digest"], remove=True)))

    def test_evidence_targets_an_attempt_or_an_artifact_and_never_a_person(self) -> None:
        on_artifact = changed(EVIDENCE, ["attempt"], remove=True) | {"artifact": "plan-1"}
        for record in (EVIDENCE, on_artifact, changed(EVIDENCE, ["rating", "value"], "good")):
            self.assertEqual(errors_for("evidence", record), [], record)
        for record in (
            changed(EVIDENCE, ["attempt"], remove=True), EVIDENCE | {"artifact": "plan-1"}, changed(EVIDENCE, ["attempt", "number"], 0),
            changed(EVIDENCE, ["attempt", "stage"], remove=True), changed(EVIDENCE, ["rating", "scale"], remove=True),
            changed(EVIDENCE, ["author"], "someone@example.com"), changed(EVIDENCE, ["author"], "Jane Doe"),
            changed(EVIDENCE, ["source"], "guess"), changed(EVIDENCE, ["recorded_at"], "yesterday"),
        ):
            self.assertTrue(errors_for("evidence", record), record)

    def test_an_unknown_cost_is_absent_and_never_zero(self) -> None:
        without_cost = copy.deepcopy(ATTEMPT)
        del without_cost["cost"], without_cost["tokens"]
        self.assertEqual(errors_for("attempt", without_cost), [])
        self.assertTrue(errors_for("attempt", changed(ATTEMPT, ["cost"], None)))

    def test_every_status_of_the_lifecycle_is_accepted_and_nothing_else(self) -> None:
        for status in ("requested", "running", "done", "failed"):
            self.assertEqual(errors_for("run", changed(RUN, ["status"], status)), [])
        for status in ("pending", "running", "done", "failed"):
            self.assertEqual(errors_for("stage-execution", changed(STAGE, ["status"], status)), [])
        for outcome in ("accepted", "rejected", "failed"):
            self.assertEqual(errors_for("attempt", changed(ATTEMPT, ["outcome"], outcome)), [])


if __name__ == "__main__":
    unittest.main()
