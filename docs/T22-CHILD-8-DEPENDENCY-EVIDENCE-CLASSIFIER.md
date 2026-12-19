 # T-22 Child PR 8 — Dependency Evidence Classifier

Adds deterministic classification that keeps README links, static directories, portfolio entries and governance contracts separate from technical evidence such as imports, API clients, workflow calls, package manifests and deployment configuration.

Technical evidence is only a candidate and is never automatically marked as a confirmed dependency. Independent validation remains required. This complements the five-repository bounded source-reference check; it does not claim exhaustive dependency discovery or live runtime integration.
