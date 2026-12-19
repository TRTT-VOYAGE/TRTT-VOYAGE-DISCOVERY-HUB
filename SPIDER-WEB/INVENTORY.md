# Spider Web Discovery — Five-Repository Pilot

**Owner:** ABU TAHER — ASHES KING  
**Observed:** 2026-12-19 (UTC)  
**Scope:** five selected public, non-fork repositories; this is a pilot, not a completed 104-repository scan.

## Inventory

| Repository | GitHub ID | Primary language | Last commit (UTC) | Last commit SHA | GitHub status |
|---|---:|---|---|---|---|
| [ABU-TAHER](https://github.com/TRTT-VOYAGE/ABU-TAHER) | 529331693 | Python | 2026-12-17 01:33:37 | `064f2af0a0f5` | PUBLIC · NOT_ARCHIVED · API_READ_OK |
| [Publishing Website](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website) | 1397728099 | HTML | 2026-12-18 21:06:36 | `e0ab8d27db2a` | PUBLIC · NOT_ARCHIVED · API_READ_OK |
| [TRTT-CLIENTFLOW](https://github.com/TRTT-VOYAGE/TRTT-CLIENTFLOW) | 1491620746 | JavaScript | 2026-12-18 21:06:19 | `599c10eee571` | PUBLIC · NOT_ARCHIVED · API_READ_OK |
| [DR-DK-SOVEREIGN-AI-OS](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS) | 1475803227 | HTML | 2026-12-18 21:05:17 | `ce48204a12c7` | PUBLIC · NOT_ARCHIVED · API_READ_OK |
| [Discovery Hub](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB) | 1491147427 | Python | 2026-12-19 02:24:39 | `31ecbd4f293c` | PUBLIC · NOT_ARCHIVED · API_READ_OK |

**Field meaning**
- *Primary language* is GitHub's repository-level `language` field, not a complete language inventory.
- *Last commit* is the committer timestamp from the first item in `GET /repos/{owner}/{repo}/commits?per_page=1`.
- *GitHub status* describes repository metadata only. It does not mean the website, app, workflow or deployment is healthy.

## Evidence and limits

- Read-only GitHub API metadata requests returned valid repository JSON for all five pilot repositories on 2026-12-19.
- Repository metadata and latest-commit data were fetched separately for each repository.
- The canonical public registry in TheRules records **89 public non-fork repositories** in its 2026-12-18 snapshot. This five-repository pilot does not replace or silently rewrite that registry.
- The Owner-stated 104-repository programme target is **NOT FULLY RECONCILED** by this pilot. Private repository names, IDs, counts and metadata are deliberately excluded from this public file.
- Live application health, deployment health, workflow health and technical dependencies are **NOT TESTED / NOT VERIFIED**.

## Machine-readable pilot input

[`pilot-manifest.json`](pilot-manifest.json) contains only these five public repository identities and stable metadata selectors. It is the default input for the pilot NPU probe and status-check script.
