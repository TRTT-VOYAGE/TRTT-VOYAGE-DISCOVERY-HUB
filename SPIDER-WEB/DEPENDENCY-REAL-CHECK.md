# T-22 — Five-Repository Dependency Real Check

**Owner:** ABU TAHER — ASHES KING  
**Observed:** 2026-12-19 UTC  
**Scope:** public pilot repositories only; default-branch source/reference search.

## Repositories checked

1. `TRTT-VOYAGE/ABU-TAHER`
2. `TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS`
3. `TRTT-VOYAGE/TRTT-CLIENTFLOW`
4. `TRTT-VOYAGE/TRTT-Voyage-Publishing-Website`
5. `TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB`

## Test method

- Read-only GitHub repository metadata and latest-commit metadata were checked for the five pilot repositories: **5/5 PASS**.
- Exact repository-identifier searches were executed in each pilot repository against the other four pilot repository names: **20 directed source-search probes executed**.
- Search hits were classified by file context: navigation/portfolio documentation, static directory data, governance contracts, or executable integration/configuration.
- A repository hyperlink or registry record was not counted as a technical dependency.

## Results

| Source repository | Evidence found | Dependency verdict |
|---|---|---|
| ABU-TAHER | Profile README, product registry, portfolio and project-directory references to OS, ClientFlow and Publishing Website; no Hub match in the targeted search | **TESTED — directory/documentation references only** |
| DR-DK-SOVEREIGN-AI-OS | README and governance references to ABU-TAHER, ClientFlow, Publishing Website and Hub; Publishing Website contract is `provisional_read_only` and `not_enrolled` | **TESTED — governance/contract references; no runtime edge proven** |
| TRTT-CLIENTFLOW | No exact identifier matches for the other four pilot repositories in the targeted code search | **TESTED — no cross-repository reference returned** |
| TRTT-Voyage-Publishing-Website | README, Wiki, navigation, static Spider Web data and interface docs reference the other pilot projects | **TESTED — navigation/static directory references only** |
| Discovery Hub | No exact identifier matches for the other four pilot repositories in the targeted code search | **TESTED — no cross-repository reference returned** |

## Explicit evidence interpretation

- OS-AI's Publishing Website contract declares `contract_status=provisional_read_only` and `enrollment_status=not_enrolled`. This is a governance record, not proof of an executing integration.
- Publishing Website's Spider Web records and navigation references identify portfolio relationships, not API calls, package imports, shared databases, build-time dependencies, or deployment coupling.
- ABU-TAHER's profile and product registry references are navigation and ownership context.
- No technical dependency edge among the five repositories met the evidence threshold in this check.

## Final result

- **TESTED:** 5/5 repository metadata reads.
- **TESTED:** 20/20 directed repository-identifier search probes executed.
- **FAILED:** 0 technical dependency claims passed the proof threshold; **0 technical dependency edges confirmed**.
- **PASS:** public directory relationships remain explicitly separate from technical dependencies.

This is a bounded static source/reference check using GitHub's indexed default-branch content. It does not claim exhaustive semantic analysis of every indirect dependency or a live runtime integration test. No repository was modified and no private repository was accessed.

**Human Leads. AI Assists. GitHub Proves.**
