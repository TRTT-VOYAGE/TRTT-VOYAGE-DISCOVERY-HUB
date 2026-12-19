"""Offline tests for deterministic KING-NPU evidence scoring."""
import importlib.util
from pathlib import Path
import unittest

MODULE_PATH = Path(__file__).parents[1] / "SPIDER-WEB" / "npu_evidence.py"
SPEC = importlib.util.spec_from_file_location("npu_evidence", MODULE_PATH)
npu_evidence = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(npu_evidence)


def valid_result():
    return {
        "repository": "TRTT-VOYAGE/Example",
        "repository_id": 12345,
        "visibility": "public",
        "archived": False,
        "default_branch": "main",
        "latest_commit_sha": "a" * 40,
        "latest_commit_authored_at": "2026-12-19T10:00:00Z",
        "latest_commit_committed_at": "2026-12-19T10:01:00+00:00",
        "repository_http_status": 200,
        "commits_http_status": 200,
        "status": "CONNECTED_METADATA_ONLY",
    }


class NpuEvidenceScoringTests(unittest.TestCase):
    def test_complete_metadata_record_scores_100_and_passes(self):
        result = npu_evidence.score_probe_result(valid_result())
        self.assertEqual(result["evidence_score"], 100)
        self.assertEqual(result["evidence_status"], "PASS")
        self.assertEqual(result["checks_passed"], 10)
        self.assertEqual(result["failed_checks"], [])

    def test_non_connected_probe_status_fails_closed(self):
        record = valid_result()
        record["status"] = "NOT_PUBLIC"
        result = npu_evidence.score_probe_result(record)
        self.assertEqual(result["evidence_status"], "FAIL")
        self.assertIn("probe_status", result["failed_checks"])

    def test_private_visibility_is_incomplete_for_connected_record(self):
        record = valid_result()
        record["visibility"] = "private"
        result = npu_evidence.score_probe_result(record)
        self.assertEqual(result["evidence_status"], "INCOMPLETE")
        self.assertIn("public_visibility", result["failed_checks"])

    def test_boolean_repository_id_is_rejected(self):
        record = valid_result()
        record["repository_id"] = True
        result = npu_evidence.score_probe_result(record)
        self.assertIn("repository_id", result["failed_checks"])

    def test_invalid_commit_sha_is_rejected(self):
        record = valid_result()
        record["latest_commit_sha"] = "short"
        result = npu_evidence.score_probe_result(record)
        self.assertIn("latest_commit_sha", result["failed_checks"])

    def test_timezone_naive_timestamp_is_rejected(self):
        record = valid_result()
        record["latest_commit_authored_at"] = "2026-12-19T10:00:00"
        result = npu_evidence.score_probe_result(record)
        self.assertIn("author_timestamp", result["failed_checks"])

    def test_non_200_api_status_is_rejected(self):
        record = valid_result()
        record["commits_http_status"] = 206
        result = npu_evidence.score_probe_result(record)
        self.assertIn("both_api_responses_http_200", result["failed_checks"])

    def test_summary_aggregates_statuses_and_average_score(self):
        assessments = [
            {"evidence_score": 100, "evidence_status": "PASS"},
            {"evidence_score": 70, "evidence_status": "INCOMPLETE"},
            {"evidence_score": 0, "evidence_status": "FAIL"},
        ]
        summary = npu_evidence.summarize_evidence_assessments(assessments)
        self.assertEqual(summary["repositories_assessed"], 3)
        self.assertEqual(summary["average_score"], 56.67)
        self.assertEqual(
            summary["status_counts"],
            {"PASS": 1, "INCOMPLETE": 1, "FAIL": 1},
        )
        self.assertEqual(
            summary["scope"],
            "PUBLIC_REPOSITORY_AND_COMMIT_METADATA_ONLY",
        )

    def test_summary_fails_closed_for_invalid_assessment(self):
        summary = npu_evidence.summarize_evidence_assessments([
            {"evidence_score": True, "evidence_status": "UNKNOWN"},
            None,
        ])
        self.assertEqual(summary["repositories_assessed"], 2)
        self.assertEqual(summary["average_score"], 0)
        self.assertEqual(
            summary["status_counts"],
            {"PASS": 0, "INCOMPLETE": 0, "FAIL": 2},
        )

    def test_empty_summary_is_deterministic(self):
        summary = npu_evidence.summarize_evidence_assessments([])
        self.assertEqual(summary["repositories_assessed"], 0)
        self.assertEqual(summary["average_score"], 0)
        self.assertEqual(
            summary["status_counts"],
            {"PASS": 0, "INCOMPLETE": 0, "FAIL": 0},
        )

    def test_non_object_input_returns_zero_score(self):
        result = npu_evidence.score_probe_result(None)
        self.assertEqual(result["evidence_score"], 0)
        self.assertEqual(result["evidence_status"], "FAIL")


if __name__ == "__main__":
    unittest.main()
