# T-22 Child PR 7 — Public Health Classifier

Adds an offline classifier for supplied GitHub metadata snapshots. It applies an explicit 90-day activity cutoff, requires timezone-aware timestamps, gives ARCHIVED precedence over activity, and rejects private and fork records.

It does not fetch repositories or assert that applications are online. The 89-repository health report remains the observed public search snapshot; this function enables repeatable reclassification from fresh evidence inputs.
