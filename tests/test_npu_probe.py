"""Offline synthetic tests for the KING-NPU metadata probe."""
import contextlib
import io
import json
import sys
import tempfile
import urllib.error
import unittest
from unittest.mock import patch
import importlib.util
from pathlib import Path

MODULE_PATH = Path(__file__).parents[1] / "SPIDER-WEB" / "npu_probe.py"
SPEC = importlib.util.spec_from_file_location("npu_probe", MODULE_PATH)
npu_probe = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(npu_probe)


class FakeResponse:
    def __init__(self, payload, status=200):
        self.payload = payload
        self.status = status

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return False

    def read(self):
        return json.dumps(self.payload).encode("utf-8")


def repository_payload(**overrides):
    payload = {
        "full_name": "TRTT-VOYAGE/Example",
        "id": 12345,
        "private": False,
        "archived": False,
        "default_branch": "main",
        "language": "Python",
        "pushed_at": "2026-12-19T00:00:00Z",
    }
    payload.update(overrides)
    return payload


def commit_payload(**overrides):
    payload = [{
        "sha": "a" * 40,
        "commit": {
            "author": {"name": "Author", "date": "2026-12-18T10:00:00Z"},
            "committer": {"name": "Committer", "date": "2026-12-18T10:01:00Z"},
        },
    }]
    if overrides:
        payload[0].update(overrides)
    return payload


class NpuProbeTests(unittest.TestCase):
    @patch("urllib.request.urlopen")
    def test_repository_and_latest_commit_both_pass(self, urlopen):
        urlopen.side_effect = [FakeResponse(repository_payload()), FakeResponse(commit_payload())]
        result = npu_probe.probe("TRTT-VOYAGE/Example")
        self.assertEqual(result["status"], "CONNECTED_METADATA_ONLY")
        self.assertEqual(result["latest_commit_sha"], "a" * 40)
        self.assertEqual(urlopen.call_count, 2)
        self.assertIn("/commits?per_page=1", urlopen.call_args_list[1].args[0].full_url)

    @patch("urllib.request.urlopen")
    def test_non_200_repository_response_is_rejected(self, urlopen):
        urlopen.return_value = FakeResponse(repository_payload(), status=202)
        result = npu_probe.probe("TRTT-VOYAGE/Example")
        self.assertEqual(result["status"], "REPOSITORY_UNEXPECTED_HTTP_STATUS")
        self.assertEqual(result["http_status"], 202)
        self.assertEqual(urlopen.call_count, 1)

    @patch("urllib.request.urlopen")
    def test_private_repository_is_rejected_before_commit_request(self, urlopen):
        urlopen.return_value = FakeResponse(repository_payload(private=True))
        result = npu_probe.probe("TRTT-VOYAGE/Example")
        self.assertEqual(result["status"], "NOT_PUBLIC")
        self.assertEqual(urlopen.call_count, 1)

    @patch("urllib.request.urlopen")
    def test_archived_repository_is_rejected(self, urlopen):
        urlopen.return_value = FakeResponse(repository_payload(archived=True))
        result = npu_probe.probe("TRTT-VOYAGE/Example")
        self.assertEqual(result["status"], "ARCHIVED")
        self.assertEqual(urlopen.call_count, 1)

    @patch("urllib.request.urlopen")
    def test_repository_identity_mismatch_is_rejected(self, urlopen):
        urlopen.return_value = FakeResponse(repository_payload(full_name="other/repo"))
        result = npu_probe.probe("TRTT-VOYAGE/Example")
        self.assertEqual(result["status"], "IDENTITY_MISMATCH")
        self.assertEqual(urlopen.call_count, 1)

    @patch("urllib.request.urlopen")
    def test_empty_latest_commit_list_is_rejected(self, urlopen):
        urlopen.side_effect = [FakeResponse(repository_payload()), FakeResponse([])]
        result = npu_probe.probe("TRTT-VOYAGE/Example")
        self.assertEqual(result["status"], "LATEST_COMMIT_MISSING")

    @patch("urllib.request.urlopen")
    def test_malformed_latest_commit_sha_is_rejected(self, urlopen):
        malformed = commit_payload(sha="not-a-sha")
        urlopen.side_effect = [FakeResponse(repository_payload()), FakeResponse(malformed)]
        result = npu_probe.probe("TRTT-VOYAGE/Example")
        self.assertEqual(result["status"], "INCOMPLETE_COMMIT_METADATA")

    @patch("urllib.request.urlopen")
    def test_non_200_commit_response_is_rejected(self, urlopen):
        urlopen.side_effect = [
            FakeResponse(repository_payload()),
            FakeResponse(commit_payload(), status=206),
        ]
        result = npu_probe.probe("TRTT-VOYAGE/Example")
        self.assertEqual(result["status"], "COMMIT_UNEXPECTED_HTTP_STATUS")
        self.assertEqual(result["http_status"], 206)

    @patch("urllib.request.urlopen")
    def test_commit_api_http_error_is_distinguished(self, urlopen):
        urlopen.side_effect = [
            FakeResponse(repository_payload()),
            urllib.error.HTTPError("https://api.github.com", 403, "forbidden", {}, None),
        ]
        result = npu_probe.probe("TRTT-VOYAGE/Example")
        self.assertEqual(result["status"], "COMMIT_API_HTTP_ERROR")
        self.assertEqual(result["http_status"], 403)

    @patch("urllib.request.urlopen")
    def test_malformed_author_timestamp_is_rejected(self, urlopen):
        malformed = commit_payload()
        malformed[0]["commit"]["author"]["date"] = "not-a-timestamp"
        urlopen.side_effect = [FakeResponse(repository_payload()), FakeResponse(malformed)]
        result = npu_probe.probe("TRTT-VOYAGE/Example")
        self.assertEqual(result["status"], "INCOMPLETE_COMMIT_METADATA")

    @patch("urllib.request.urlopen")
    def test_timezone_naive_committer_timestamp_is_rejected(self, urlopen):
        malformed = commit_payload()
        malformed[0]["commit"]["committer"]["date"] = "2026-12-18T10:01:00"
        urlopen.side_effect = [FakeResponse(repository_payload()), FakeResponse(malformed)]
        result = npu_probe.probe("TRTT-VOYAGE/Example")
        self.assertEqual(result["status"], "INCOMPLETE_COMMIT_METADATA")

    def test_cli_output_includes_deterministic_evidence_assessment(self):
        manifest = {
            "scope": "public_pilot_only",
            "repositories": [{
                "full_name": "TRTT-VOYAGE/Example",
                "visibility": "public",
                "archived": False,
            }],
        }
        successful_probe = {
            "repository": "TRTT-VOYAGE/Example",
            "repository_id": 12345,
            "visibility": "public",
            "default_branch": "main",
            "archived": False,
            "latest_commit_sha": "a" * 40,
            "latest_commit_authored_at": "2026-12-19T10:00:00Z",
            "latest_commit_committed_at": "2026-12-19T10:01:00+00:00",
            "status": "CONNECTED_METADATA_ONLY",
            "repository_http_status": 200,
            "commits_http_status": 200,
        }
        with tempfile.TemporaryDirectory() as directory:
            manifest_path = Path(directory) / "manifest.json"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            output = io.StringIO()
            with patch.object(sys, "argv", ["npu_probe.py", "--manifest", str(manifest_path)]):
                with patch.object(npu_probe, "probe", return_value=successful_probe):
                    with contextlib.redirect_stdout(output):
                        exit_code = npu_probe.main()
        payload = json.loads(output.getvalue())
        self.assertEqual(exit_code, 0)
        self.assertEqual(payload["results"][0]["evidence"]["evidence_score"], 100)
        self.assertEqual(payload["results"][0]["evidence"]["evidence_status"], "PASS")
        self.assertEqual(payload["evidence_summary"]["repositories_assessed"], 1)
        self.assertEqual(payload["evidence_summary"]["average_score"], 100)
        self.assertEqual(payload["evidence_summary"]["status_counts"]["PASS"], 1)

    @patch("urllib.request.urlopen")
    def test_invalid_repository_name_does_not_make_request(self, urlopen):
        result = npu_probe.probe("not-a-canonical-name")
        self.assertEqual(result["status"], "INVALID_INPUT")
        urlopen.assert_not_called()


if __name__ == "__main__":
    unittest.main()
