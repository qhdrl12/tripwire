# TaskGraph Separation Note

Generated: 2026-03-15

## Status

Current decision:

- keep `TaskGraph` as the Tier 0 contract
- do not split immutable plan and mutable runtime state yet

Reason:

- the current harness goal is minimal, stable completion semantics
- splitting now would add another core contract before runtime pain proves it is necessary
- current `TaskGraph` fields are sufficient for lightweight and full execution paths

## Why This Note Exists

The current `TaskGraph` carries both:

- decomposition structure
- minimal runtime state needed for completion control

This is acceptable for Tier 0, but it may become too mixed once the harness adds richer runtime behavior.

## Triggers For Future Separation

Consider splitting `TaskGraph` when any of these become important:

- durable event store or replayable runtime state
- resumable sessions across process or host restarts
- background workers as a normal execution mode
- retry history and blocker history need auditability
- multiple hosts must share the same mutable task ledger
- plan revisions and runtime execution history need independent lifecycles

## Recommended Future Shape

If separation becomes necessary, use:

- `TaskGraph`
  - immutable decomposition contract
  - task identity
  - dependency edges
  - acceptance references
  - verification hints
  - graph-level completion policy

- `TaskRunState` or `TaskExecutionState`
  - mutable runtime ledger
  - task status
  - retry counts
  - blocker reasons
  - integration status
  - execution timestamps
  - runtime evidence references

## Migration Rule

If this split is introduced later:

1. keep `TaskGraph` backward-compatible as the planning contract
2. move mutable fields out gradually rather than redefining the graph abruptly
3. preserve `CompletionDecision` semantics while changing runtime representation

## Current Recommendation

Do not split yet.

Treat the current `TaskGraph` as:

- immutable enough for planning
- mutable enough for minimal completion control

Revisit only when Tier 2 or Tier 3 runtime requirements become real.
