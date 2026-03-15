# Reference Flow

Generated: 2026-03-15

## Goal

Define the canonical runtime flow for the hybrid agent harness independent of any host.

This flow is the behavioral contract that Claude Code, OpenCode, Codex CLI, and Gemini CLI adapters should preserve.

The goal of this flow is not only to start work.
The goal is to drive requests to a correct terminal outcome with the fewest necessary moving parts.

By default, the harness should enter this flow automatically based on request characteristics.
The user should only need to state intent unless override is necessary.

## Primary Flow

```text
User Request
  -> Intent Gateway
  -> Decide: answer | clarify | specify | execute
  -> If needed, run Spec Engine
  -> Emit immutable WorkSpec
  -> Build TaskGraph
  -> Route tasks by category
  -> Execute foreground + background work
  -> Run staged verification
  -> Apply completion control
  -> Emit CompletionDecision
```

## Step Definitions

### 1. Intake

Input:

- raw user request
- current workspace signal
- optional adapter-local metadata when needed

Output:

- normalized request input
- contract: `schemas/request-input.schema.yaml`

```yaml
request_input:
  request_id: req_001
  cwd: /workspace/project
  user_text: "Add auth and keep existing session flow"
```

Adapter metadata may exist at runtime, but it is not part of the core harness contract and should not be exposed as a required user concern.

### 2. Intent Gateway

Responsibilities:

- classify request mode
- detect ambiguity
- decide whether direct answer is sufficient
- decide whether a `WorkSpec` is required
- automatically choose the smallest valid path

Possible results:

- `answer`
- `research`
- `specify`
- `implement`
- `debug`
- `refactor`

### 3. Spec Decision

Create or revise a `WorkSpec` when:

- the task is open-ended
- the task touches multiple areas
- the success criteria are unclear
- the task is risky
- the request is ambiguous
- the request needs concrete confirmation before implementation can safely begin
- the user explicitly wants planning/clarification

Use a lightweight `WorkSpec` when:

- the task is trivial
- the task is single-step and low-risk
- the task is a 1-file local fix with clear acceptance

Skip spec generation entirely only when:

- the user wants a direct explanation only

Decision thresholds should follow:

- `docs/flows/decision-thresholds.md`
- `docs/flows/automatic-intervention.md`

### 4. Brownfield Exploration

If the workspace is non-trivial:

- scan manifests
- sample architecture patterns
- detect test/build/lint commands
- detect existing conventions

This output is attached to `WorkSpec.codebase_context`.

### 5. WorkSpec Emission

The harness emits an immutable `WorkSpec`.

It contains:

- clarified goal
- constraints
- acceptance criteria
- codebase context
- execution policy
- verification policy
- spec level: `lightweight` or `full`

All subsequent execution must reference a specific `WorkSpec.id`.

### 6. TaskGraph Generation

The planner decomposes `WorkSpec` into executable tasks.

Rules:

- keep the graph explicit
- model dependencies directly
- allow a lightweight single-task graph for local direct execute work
- mark tasks as required, blocking, enabled, and integration-relevant
- mark tasks as foreground or background eligible only when the runtime supports it
- attach verification hints to each task

### 7. Category Routing

Each task is mapped to a capability category.

Examples:

- `quick-fix`
- `code-implementation`
- `deep-research`
- `verification`
- `architecture`

Host adapters may vary model/provider choice, but category semantics must stay stable.

### 8. Execution

The coordinator runs:

- foreground tasks for the critical path
- optional background tasks for independent work when enabled

Execution invariants:

- every task references `task_id`
- every tool action is captured in structured runtime state
- edits use guarded tooling
- retries are bounded

### 9. Completion Control

The harness must explicitly decide whether work is:

- in progress
- completed
- completed_with_warnings
- blocked
- failed
- needs_spec_revision

Completion control exists to prevent false completion.

Signals that should block completion:

- acceptance criteria uncovered but unverified
- background work not integrated
- semantic mismatch with `WorkSpec`
- critical tool failures without explicit escalation
- agent self-report without supporting evidence

### 10. Verification

Stages:

1. mechanical
2. semantic
3. consensus when triggered

Completion is valid only if the verification floor and all required stages pass according to `WorkSpec.verification_policy`.
Verification should be automatic when implementation has occurred.

Verification floor is derived from the required verification stages in `WorkSpec.verification_policy`.

### 11. Completion Decision

Possible terminal outcomes:

- `completed`
- `completed_with_warnings`
- `blocked`
- `failed`
- `needs_spec_revision`

Non-terminal state:

- `in_progress`

The runtime should not silently convert one state into another.

## Retry Flow

```text
Task fails
  -> classify failure type
  -> retry if bounded and local
  -> escalate if policy/risk/spec problem
  -> emit event
```

Retry is valid for:

- transient tool errors
- temporary model/provider failures
- recoverable stale-edit conflicts

Retry is not valid for:

- missing requirements
- contradictory constraints
- unresolved spec ambiguity

## Spec Revision Flow

```text
Execution discovers goal mismatch
  -> semantic drift detected
  -> verifier or coordinator requests spec revision
  -> new WorkSpec version minted
  -> execution restarts against new version when policy allows automatic recovery
```

Spec revision must never mutate the active `WorkSpec` in place.

## Host Adapter Requirement

Each host must preserve:

- immutable `WorkSpec`
- category-based routing
- staged verification
- structured task state
- canonical `CompletionDecision`

Each host may customize:

- UI surface
- command syntax
- local tool naming
- model/provider mapping

## Minimal Reference Invariants

- no execution without explicit request or valid policy
- no silent goal mutation
- no completion without verification
- no completion based solely on agent self-assertion
- no silent abandonment of partially complete work
- no unsafe edit path by default
- no host-specific behavior in core contracts
