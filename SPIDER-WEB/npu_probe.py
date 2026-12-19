#!/usr/bin/env python3
"""Read-only KING-NPU repository and latest-commit metadata probe."""
from __future__ import annotations

import argparse
import importlib.util
from datetime import datetime
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

DEFAULT_MANIFEST = Path(__file__).with_name("pilot-manifest.json")
API_HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "TRTT-VOYAGE-KING-NPU-Probe",
    "X-GitHub-Api-Version": "2022-11-28",
}


def _get_json(url: str) -> tuple[Any, int]:
    request = urllib.request.Request(url, headers=API_HEADERS, method="GET")
    with urllib.request.urlopen(request, timeout=15) as response:
        payload = json.loads(response.read().decode("utf-8"))
        return payload, response.status


def _api_error(full_name: str, exc: Exception, *, commit: bool = False) -> dict[str, Any]:
    prefix = "COMMIT_API" if commit else "API"
    if isinstance(exc, urllib.error.HTTPError):
        return {
            "repository": full_name,
            "status": f"{prefix}_HTTP_ERROR",
            "http_status": exc.code,
        }
    return {
        "repository": full_name,
        "status": f"{prefix}_READ_ERROR",
        "error_type": type(exc).__name__,
    }


def _is_timezone_aware_timestamp(value: Any) -> bool:
    if not isinstance(value, str) or not value.strip():
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return parsed.tzinfo is not None and parsed.utcoffset() is not None


def probe(full_name: str) -> dict[str, Any]:
    if (
        not isinstance(full_name, str)
        or full_name.count("/") != 1
        or any(ch.isspace() for ch in full_name)
        or any(not part for part in full_name.split("/"))
    ):
        return {"repository": full_name, "status": "INVALID_INPUT"}

    try:
        repository, repository_http_status = _get_json(
            f"https://api.github.com/repos/{full_name}"
        )
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError,
            UnicodeError, json.JSONDecodeError) as exc:
        return _api_error(full_name, exc)

    if repository_http_status != 200:
        return {
            "repository": full_name,
            "status": "REPOSITORY_UNEXPECTED_HTTP_STATUS",
            "http_status": repository_http_status,
        }
    if not isinstance(repository, dict):
        return {"repository": full_name, "status": "MALFORMED_REPOSITORY_RESPONSE"}
    actual_name = repository.get("full_name")
    if not isinstance(actual_name, str) or actual_name.casefold() != full_name.casefold():
        return {"repository": full_name, "status": "IDENTITY_MISMATCH"}
    if repository.get("private") is not False:
        return {"repository": full_name, "status": "NOT_PUBLIC"}
    if repository.get("archived") is not False:
        return {"repository": full_name, "status": "ARCHIVED"}
    repository_id = repository.get("id")
    default_branch = repository.get("default_branch")
    if (
        not isinstance(repository_id, int)
        or isinstance(repository_id, bool)
        or repository_id <= 0
        or not isinstance(default_branch, str)
        or not default_branch.strip()
        or "language" not in repository
    ):
        return {"repository": full_name, "status": "INCOMPLETE_METADATA"}

    try:
        commits, commits_http_status = _get_json(
            f"https://api.github.com/repos/{full_name}/commits?per_page=1"
        )
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError,
            UnicodeError, json.JSONDecodeError) as exc:
        return _api_error(full_name, exc, commit=True)

    if commits_http_status != 200:
        return {
            "repository": full_name,
            "status": "COMMIT_UNEXPECTED_HTTP_STATUS",
            "http_status": commits_http_status,
        }
    if not isinstance(commits, list) or not commits:
        return {"repository": full_name, "status": "LATEST_COMMIT_MISSING"}
    latest = commits[0]
    if not isinstance(latest, dict):
        return {"repository": full_name, "status": "MALFORMED_COMMIT_RESPONSE"}
    sha = latest.get("sha")
    commit = latest.get("commit")
    if (
        not isinstance(sha, str)
        or re.fullmatch(r"[0-9a-fA-F]{40}", sha) is None
        or not isinstance(commit, dict)
    ):
        return {"repository": full_name, "status": "INCOMPLETE_COMMIT_METADATA"}
    author = commit.get("author")
    committer = commit.get("committer")
    if (
        not isinstance(author, dict)
        or not isinstance(committer, dict)
        or not _is_timezone_aware_timestamp(author.get("date"))
        or not _is_timezone_aware_timestamp(committer.get("date"))
    ):
        return {"repository": full_name, "status": "INCOMPLETE_COMMIT_METADATA"}

    return {
        "repository": full_name,
        "repository_id": repository_id,
        "visibility": "public",
        "default_branch": default_branch,
        "archived": False,
        "language": repository.get("language"),
        "pushed_at": repository.get("pushed_at"),
        "latest_commit_sha": sha,
        "latest_commit_author": author.get("name"),
        "latest_commit_committer": committer.get("name"),
        "latest_commit_authored_at": author["date"],
        "latest_commit_committed_at": committer["date"],
        "status": "CONNECTED_METADATA_ONLY",
        "repository_http_status": repository_http_status,
        "commits_http_status": commits_http_status,
    }


def _load_evidence_module():
    """Load the sibling pure-Python evidence module without package installation."""
    scorer_path = Path(__file__).with_name("npu_evidence.py")
    spec = importlib.util.spec_from_file_location("npu_evidence", scorer_path)
    if spec is None or spec.loader is None:
        raise RuntimeError("KING-NPU evidence scorer could not be loaded")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    args = parser.parse_args()
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        repositories = manifest["repositories"]
        if manifest.get("scope") != "public_pilot_only":
            raise ValueError("manifest scope must be public_pilot_only")
        if not isinstance(repositories, list) or not repositories:
            raise ValueError("manifest repositories must be a non-empty array")
        for item in repositories:
            if not isinstance(item, dict):
                raise ValueError("each repository record must be an object")
            if item.get("visibility") != "public":
                raise ValueError("private records are forbidden in the public NPU probe")
            if item.get("archived") is not False:
                raise ValueError("archived records are not eligible for this pilot")
            if not isinstance(item.get("full_name"), str):
                raise ValueError("each repository record needs a full_name")
    except (OSError, UnicodeError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        print(json.dumps({"status": "INVALID_MANIFEST", "error": str(exc)}), file=sys.stderr)
        return 2

    results = [probe(item["full_name"]) for item in repositories]
    evidence_module_path = Path(__file__).with_name("npu_evidence.py")
    evidence_module = _load_evidence_module()
    score_probe_result = evidence_module.score_probe_result
    results = [
        {**item, "evidence": score_probe_result(item)}
        for item in results
    ]
    evidence_summary = evidence_module.summarize_evidence_assessments(
        [item["evidence"] for item in results]
    )
    passed = sum(item.get("status") == "CONNECTED_METADATA_ONLY" for item in results)
    print(json.dumps({
        "probe": "KING-NPU",
        "mode": "READ_ONLY_PUBLIC_REPOSITORY_AND_COMMIT_METADATA",
        "repositories_checked": len(results),
        "connected_metadata_only": passed,
        "failed": len(results) - passed,
        "evidence_summary": evidence_summary,
        "runtime_health": "NOT_TESTED",
        "results": results,
    }, indent=2, sort_keys=True))
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
