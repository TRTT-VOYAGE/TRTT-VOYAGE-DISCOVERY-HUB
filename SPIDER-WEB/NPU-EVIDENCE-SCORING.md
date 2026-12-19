# KING-NPU Evidence Scoring Contract

**Owner:** ABU TAHER — ASHES KING  
**Status:** Implemented as an offline, deterministic scoring utility  
**Scope:** Public repository and latest-commit metadata only

## Purpose

SPIDER-WEB/npu_evidence.py evaluates one result object returned by the KING-NPU metadata probe. It assigns ten equally weighted checks, each worth 10 points, for a score from 0 to 100.

## Evidence checks

1. Probe status is CONNECTED_METADATA_ONLY.
2. Repository identity has the canonical owner/name shape.
3. Repository ID is a positive integer (not a boolean).
4. Visibility is explicitly public.
5. Repository is explicitly not archived.
6. Default branch is a non-empty string.
7. Latest commit SHA is exactly 40 hexadecimal characters.
8. Author timestamp is ISO-8601 with an explicit UTC offset.
9. Committer timestamp is ISO-8601 with an explicit UTC offset.
10. Repository and commit API responses both report HTTP 200.

## Status rules

- PASS — all ten checks pass (100/100).
- INCOMPLETE — the probe says metadata is connected, but one or more evidence fields fail validation.
- FAIL — the probe status is not CONNECTED_METADATA_ONLY, or the input is not an object.

The result includes failed_checks, making the score auditable rather than opaque. The T-47 CLI report embeds this assessment under each result's evidence field. T-48 adds a report-level `evidence_summary` with the assessed repository count, two-decimal average score, and PASS/INCOMPLETE/FAIL counts. Invalid assessment objects or statuses are counted as FAIL, and invalid scores contribute zero.

## Use

    from npu_evidence import score_probe_result
    assessment = score_probe_result(probe_result)

The utility is pure and offline. It does not call GitHub, alter probe behavior, inspect private repositories, or grant approval authority.

## Interpretation boundary

A 100/100 score proves only that the supplied public metadata record satisfies this scoring contract. It does not prove live runtime health, application availability, deployment, clone/push access, cross-repository writes, or autonomous KING-NPU operation.

## Verification

- Source implementation: T-46 Child PR.
- CLI integration: T-47 Child PR; every result now carries an evidence object in the JSON report.
- Aggregate summary: T-48 Child PR; report-level summary is derived only from those per-repository evidence objects.
- Synthetic unit tests: run by the repository quality workflow when the PR is opened.
- Live API execution and production runtime: NOT TESTED.
