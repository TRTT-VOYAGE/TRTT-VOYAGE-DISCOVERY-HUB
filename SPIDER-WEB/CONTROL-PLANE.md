# Spider Web Control Plane V2 — 104-Repositories

**Owner:** ABU TAHER — ASHES KING  
**Snapshot:** 2026-12-19 UTC  
**Public/private boundary:** public fleet evidence plus private aggregate count only.

## Fleet pulse

| Signal | Result | Meaning |
|---|---:|---|
| Public repositories | 89 | Public non-fork registry and live public-only search |
| Private repositories | 15 | Owner-attested aggregate count only; no private identities stored here |
| Total programme count | **104** | **89 Public + 15 Private = 104 RECONCILED** |
| Public repository activity | 89 ACTIVE | GitHub public-only search; pushed within 90 days |
| Public stale repositories | 0 | GitHub public-only search; no push before 2026-09-20 |
| Public archived repositories | 0 | GitHub public-only archived query |
| Five-repository metadata pilot | 5 / 5 PASS | Read-only GitHub metadata and latest-commit reads |
| Five-repository dependency check | TESTED | 20 directed source-reference probes; zero technical dependency edges confirmed |
| Application/runtime uptime | NOT CLAIMED | Repository activity is not service uptime |
| Private per-repository state | PRIVATE | No names, IDs, URLs, code, metadata, or per-repo statuses in this public control plane |

## Public/private lane separation

### Public lane
- Uses the 89 public non-fork repository records.
- Reports repository activity as ACTIVE / STALE / ARCHIVED based on GitHub push/archival metadata.
- Stores public repository identifiers and public evidence only.

### Private lane
- Private count: **15 (Owner-attested)**.
- Private identities, names, IDs, URLs, code, language, commits, dependency edges, access results and metadata remain outside this public repository.
- The public lane receives only the integer count 15 and the aggregate reconciliation result.

## Linked evidence artifacts

- [89 + 15 = 104 reconciliation — PR #83](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB/pull/83)
- [Private Lane design — this T-22 Child PR](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB/pull/84)
- [Five-repository dependency real check — this T-22 Child PR](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB/pull/85)
- [89-public repository health — this T-22 Child PR](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB/pull/86)

## Status semantics

- **ACTIVE / STALE / ARCHIVED:** GitHub repository activity/archival classification only.
- **TESTED:** the bounded read-only metadata and source-reference checks were executed.
- **RECONCILED:** aggregate arithmetic 89 + 15 = 104; the private count remains Owner-attested.
- **NOT CLAIMED:** runtime uptime, deployment health, or private repository connectivity.

**Human Leads. AI Assists. GitHub Proves.**
