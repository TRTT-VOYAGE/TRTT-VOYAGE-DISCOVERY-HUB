# Spider Web — Private Lane Design

**Owner:** ABU TAHER — ASHES KING  
**Design scope:** isolated handling for the Owner-attested private repository count.  
**Public disclosure rule:** aggregate count only.

## Public boundary

The public Spider Web may display only:

- `Private repositories: 15 (Owner-attested count)`
- `Total programme count: 89 Public + 15 Private = 104`

The public repository MUST NOT contain private repository names, IDs, URLs, slugs, pseudonyms, code, file paths, commit hashes, languages, topics, metadata, dependency edges, access results, or per-repository status. No private manifest or redacted per-repository list is to be committed here.

## Private Lane architecture

1. **Owner-controlled source:** the private inventory remains in an Owner-controlled private system/repository, never mirrored into this public repository.
2. **Separate credentials:** private access credentials stay in the approved secret manager or local credential store. Never paste tokens into chat, issues, PRs, logs, or public Actions output.
3. **Least privilege:** use read-only access by default; grant repository-scoped access only when a specific operation requires it.
4. **Local processing:** private metadata is processed inside the private boundary. No private identifiers are sent to public logs, telemetry, artifacts, cache keys, or public CI.
5. **Aggregate-only export:** the public control plane receives only the integer count and a coarse reconciliation status. No stable pseudonymous IDs are exported because they can still enable correlation.
6. **Independent audit:** private evidence is retained privately with observed time, source, permission scope, result, and integrity digest. Digests and evidence payloads are not published if they could enable inference.
7. **Failure isolation:** if private access is unavailable, the lane reports a private internal failure and does not downgrade or leak into the public lane.
8. **Owner approval:** onboarding, access changes, private scans, cross-repository writes, workflow dispatch, release, and deployment require separate explicit Owner authorization.

## Data flow

```text
Owner-controlled private inventory
          |
          v
Private read-only verifier
          |
          v
Private evidence store / audit
          |
          +---- aggregate count only ----> Public Spider Web control plane
          |
          +---- private detail remains private
```

## Acceptance criteria

- [x] Public design contains no private repository identifiers or private inventory.
- [x] Public output is restricted to count 15 and the aggregate 104 reconciliation.
- [x] Private lane is logically and operationally separate from the public registry.
- [x] No credential, private scan, workflow dispatch, or repository write is performed by this design.
- [ ] Private implementation and private evidence store: Owner-controlled follow-on work, not part of this public design PR.

**Status:** DESIGN DELIVERED. No private repository was accessed or enumerated.  
**Human Leads. AI Assists. GitHub Proves.**
