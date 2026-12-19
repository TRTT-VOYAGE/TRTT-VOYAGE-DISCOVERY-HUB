"""Deterministic evidence scoring for KING-NPU public metadata probe results.

This module is pure and offline: it performs no network or GitHub operations.
A PASS means the supplied metadata record satisfies this evidence contract only;
it does not establish runtime health, deployment, or repository write access.
"""
from __future__ import annotations

import re
from datetime import datetime
from typing import Any

_SHA_PATTERN = re.compile(r"[0-9a-fA-F]{40}")


def _valid_timestamp(value: Any) -> bool:
    if not isinstance(value, str) or not value.strip():
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return parsed.tzinfo is not None and parsed.utcoffset() is not None


def score_probe_result(result: Any) -> dict[str, Any]:
    """Return a stable 0–100 evidence score and explicit failed checks."""
    if not isinstance(result, dict):
        return {
            "evidence_score": 0,
            "evidence_status": "FAIL",
            "checks_passed": 0,
            "checks_total": 10,
            "failed_checks": ["probe_result_object"],
            "scope": "PUBLIC_REPOSITORY_AND_COMMIT_METADATA_ONLY",
        }

    checks = {
        "probe_status": result.get("status") == "CONNECTED_METADATA_ONLY",
        "repository_identity": (
            isinstance(result.get("repository"), str)
            and result["repository"].count("/") == 1
            and all(result["repository"].split("/"))
            and not any(ch.isspace() for ch in result["repository"])
        ),
        "repository_id": (
            isinstance(result.get("repository_id"), int)
            and not isinstance(result.get("repository_id"), bool)
            and result["repository_id"] > 0
        ),
        "public_visibility": result.get("visibility") == "public",
        "not_archived": result.get("archived") is False,
        "default_branch": (
            isinstance(result.get("default_branch"), str)
            and bool(result["default_branch"].strip())
        ),
        "latest_commit_sha": (
            isinstance(result.get("latest_commit_sha"), str)
            and _SHA_PATTERN.fullmatch(result["latest_commit_sha"]) is not None
        ),
        "author_timestamp": _valid_timestamp(result.get("latest_commit_authored_at")),
        "committer_timestamp": _valid_timestamp(result.get("latest_commit_committed_at")),
        "both_api_responses_http_200": (
            result.get("repository_http_status") == 200
            and result.get("commits_http_status") == 200
        ),
    }
    passed = sum(checks.values())
    failed = [name for name, valid in checks.items() if not valid]
    score = passed * 10

    if result.get("status") != "CONNECTED_METADATA_ONLY":
        status = "FAIL"
    elif failed:
        status = "INCOMPLETE"
    else:
        status = "PASS"

    return {
        "evidence_score": score,
        "evidence_status": status,
        "checks_passed": passed,
        "checks_total": len(checks),
        "failed_checks": failed,
        "scope": "PUBLIC_REPOSITORY_AND_COMMIT_METADATA_ONLY",
    }


def summarize_evidence_assessments(assessments: Any) -> dict[str, Any]:
    """Summarize per-repository assessments without overstating their scope."""
    if not isinstance(assessments, list):
        assessments = []

    status_counts = {"PASS": 0, "INCOMPLETE": 0, "FAIL": 0}
    total_score = 0
    for assessment in assessments:
        if not isinstance(assessment, dict):
            status_counts["FAIL"] += 1
            continue
        status = assessment.get("evidence_status")
        if status not in status_counts:
            status = "FAIL"
        status_counts[status] += 1
        score = assessment.get("evidence_score")
        if (
            not isinstance(score, int)
            or isinstance(score, bool)
            or score < 0
            or score > 100
        ):
            score = 0
        total_score += score

    count = len(assessments)
    return {
        "repositories_assessed": count,
        "average_score": round(total_score / count, 2) if count else 0,
        "status_counts": status_counts,
        "scope": "PUBLIC_REPOSITORY_AND_COMMIT_METADATA_ONLY",
    }
