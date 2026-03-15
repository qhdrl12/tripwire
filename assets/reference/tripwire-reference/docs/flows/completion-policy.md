# Completion Policy

Generated: 2026-03-15

## Goal

Define how the hybrid agent harness determines whether a request has been handled completely.

This document is canonical for completion semantics.

## Core Rule

The harness is not successful because the agent produced output.

The harness is successful only when the request reaches a valid terminal state:

- `completed`
- `completed_with_warnings`
- `blocked`
- `failed`
- `needs_spec_revision`

Anything else is still in progress.

## Why This Exists

Agent systems often fail by:

- stopping after the first plausible patch
- claiming success without verification
- leaving background work unmerged
- confusing “no more ideas” with “done”

Completion policy exists to make those failures explicit.

## Completion Requirements

The harness may mark a request `completed` only if all are true:

1. the active `WorkSpec` remains valid
2. required acceptance criteria are addressed
3. required verification stages pass
4. the verification floor is satisfied
5. no unresolved critical errors remain
6. no required enabled execution dependencies remain outstanding
7. no escalation condition is active

Verification floor means:

- at least one verification stage required by policy has passed
- no verification stage marked `required` has failed or remained unrun

## Completion Controller

The runtime should contain a dedicated `Completion Controller`.

Responsibilities:

- evaluate whether work may terminate
- reject false positives
- decide continuation vs escalation
- emit terminal state events

Inputs:

- active `WorkSpec`
- task graph state
- tool outcomes
- optional background job state when enabled
- verification results
- drift measurements

Outputs:

- `continue`
- `retry`
- `escalate`
- `complete`
- `revise_spec`

Canonical output contract:

- `schemas/completion-decision.schema.yaml`
- `docs/core/completion-matrix.md`

The completion controller should reject any `CompletionDecision` that violates the completion matrix, even if the object is structurally well-formed.

## False Completion Signals

The following are not sufficient evidence of completion:

- “done”
- “implemented”
- “looks good”
- “tests seem okay”
- “main task finished”

The harness must treat such signals as advisory only.

## Continue Conditions

Continue work when:

- a required task is incomplete
- a required verification stage has not run
- a background dependency is unresolved
- an edit was rejected and recovery is possible
- semantic verification is inconclusive but recoverable
- verification floor is not yet satisfied

## Escalation Conditions

Escalate when:

- constraints conflict
- codebase evidence contradicts the active `WorkSpec`
- repeated retries do not reduce failure
- a security/auth/deployment risk exceeds policy
- human input is required to resolve ambiguity

## Spec Revision Conditions

Request spec revision when:

- the clarified goal is no longer valid
- acceptance criteria are incomplete or contradictory
- execution reveals a materially different problem than the one specified

Spec revision should mint a new `WorkSpec` version.
`needs_spec_revision` is terminal unless project policy explicitly allows automatic spec regeneration and restart.

## Terminal States

### completed

Use when required work and required verification have passed.

### completed_with_warnings

Use when the core goal is complete but non-blocking warnings remain and policy allows termination.

### blocked

Use when the request cannot continue without external input or dependency resolution.

### failed

Use when the harness exhausted valid recovery paths.

### needs_spec_revision

Use when execution should pause until a revised contract is minted.

## Host Adapter Rule

No host may weaken completion semantics.

Hosts may change:

- UI
- command shape
- notification style

Hosts may not change:

- required terminal states
- false-completion rejection
- requirement for verification-backed completion

Recommended supporting contract:

- `schemas/verification-result.schema.yaml`
- `schemas/completion-decision.schema.yaml`
