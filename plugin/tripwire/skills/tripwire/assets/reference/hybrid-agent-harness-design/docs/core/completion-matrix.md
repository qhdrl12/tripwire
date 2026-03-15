# Completion Matrix

Generated: 2026-03-15

## Goal

Constrain the valid relationship between `CompletionDecision.state` and `CompletionDecision.action`.

This exists because the schema format used in this repository is descriptive and does not enforce full conditional validation.

## Canonical State / Action Pairs

### `in_progress`

Allowed actions:

- `continue`
- `retry`
- `escalate`
- `revise_spec`

Not allowed:

- `complete`

### `completed`

Allowed actions:

- `complete`

Required conditions:

- verification floor satisfied
- all required verification stages passed
- no required tasks unfinished
- no active escalation
- no blocking reasons remain

### `completed_with_warnings`

Allowed actions:

- `complete`

Required conditions:

- core goal completed
- verification floor satisfied
- warnings are non-blocking
- at least one warning is present

### `blocked`

Allowed actions:

- `escalate`
- `continue`

Required conditions:

- at least one explicit blocking reason exists

### `failed`

Allowed actions:

- `escalate`

Required conditions:

- valid recovery paths exhausted
- at least one explicit failure or blocking reason exists

### `needs_spec_revision`

Allowed actions:

- `revise_spec`

Required conditions:

- current `WorkSpec` is no longer safe or valid for execution
- at least one explicit revision reason exists

## Required Supporting Detail

The following should be present when relevant:

- `blocking_reasons` for `blocked`, `failed`, and `needs_spec_revision`
- `incomplete_task_ids` when unfinished required work prevents completion
- `warnings` when using `completed_with_warnings`

## Practical Rule

This matrix is intentionally narrow.

It does not try to encode every runtime nuance.
It exists to prevent obviously invalid terminal decisions such as:

- `completed` with `action=retry`
- `blocked` without `blocking_reasons`
- `completed_with_warnings` without `warnings`

## Rule

If a host/runtime cannot produce a valid state/action pair under this matrix, it should not claim completion.
