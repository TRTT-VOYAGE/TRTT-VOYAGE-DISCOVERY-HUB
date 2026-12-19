# T-22 Child PR 6 — Private Aggregate Export Guard

Adds a deterministic offline public-export guard. It accepts aggregate integer counts only, emits six allowlisted fields, and rejects unexpected fields such as private names, IDs, URLs, paths, or metadata. It reconciles 89 public + 15 Owner-attested private = 104 total.

The 15 remains Owner-attested; this code does not access or enumerate private repositories. No network, GitHub API, credentials, workflow dispatch, or deployment is used.
