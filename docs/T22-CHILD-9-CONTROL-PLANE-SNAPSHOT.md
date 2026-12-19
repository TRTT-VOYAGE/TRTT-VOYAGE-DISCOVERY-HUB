 # T-22 Child PR 9 — Control-Plane Snapshot Builder

Composes the T-22 aggregate, 89-row public health evidence, and dependency-probe counts into a deterministic snapshot object. The private lane is exported as NOT_EXPORTED; only its aggregate integer count is included.

Inputs must be supplied by upstream evidence collectors. This builder performs no collection, network access, private access, or runtime health probing. It rejects missing public rows and impossible dependency counts.
