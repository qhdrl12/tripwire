# Extension Tiers

Generated: 2026-03-15

## Goal

Separate the minimal harness core from optional expansion layers.

This prevents overdesign while still allowing stronger implementations where needed.

## Tier 0: Minimal Core

These are the smallest required parts of the harness:

- `RequestInput`
- `WorkSpec`
- `TaskGraph`
- `VerificationResult`
- `CompletionDecision`
- completion control
- guarded edit path
- verification floor enforcement
- direct execute as a lightweight contract path

If a system lacks these, it is not this harness.

## Tier 1: Recommended Operational Support

These are not core, but strongly useful for real work:

- next-step guidance
- light runtime status reporting
- advisory project overlay rules
- reusable decision thresholds

These improve continuity without changing the core semantics.

## Tier 2: Durable Runtime Expansion

Use when tasks span longer sessions or multiple retries:

- event store
- resumable sessions
- durable job tracking
- spec revision history

This tier is valuable, but not required for the minimal harness.

## Tier 3: Rich Orchestration Expansion

Use when throughput matters more than simplicity:

- background workers
- category-routed parallel delegation
- richer routing policies
- host-integrated progress UX

This tier should only be added if it measurably improves completion quality.

## Tier 4: Productized Host Layer

Host-specific richness:

- plugin ecosystems
- slash commands
- hot-reloaded skills
- rich dashboards
- deep hook surfaces

This is implementation convenience, not harness identity.

## Rule

When building for a new project:

1. start at Tier 0
2. add Tier 1 if continuity matters
3. add higher tiers only when justified by real workflow pain

Tier 0 does not require durable event sourcing or background workers.
Those belong to higher tiers unless a project explicitly promotes them.

Higher-tier observability references should live outside `schemas/`.

TaskGraph plan/runtime separation is also deferred by default.
See `docs/architecture/task-graph-separation-note.md`.

## Anti-Pattern

Starting at Tier 3 or Tier 4 before Tier 0 is stable.
