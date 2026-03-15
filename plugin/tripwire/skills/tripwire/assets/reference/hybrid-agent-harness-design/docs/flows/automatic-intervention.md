# Automatic Intervention

Generated: 2026-03-15

## Goal

Define how the harness should automatically intervene across stages without requiring the user to manually request each step.

This is a core behavior of the harness, not a host-specific convenience feature.

## Core Rule

The user should express intent, not orchestrate the harness.

This means the user should not need to manually invoke:

- `WorkSpec`
- `TaskGraph`
- `VerificationResult`
- `CompletionDecision`

Default behavior:

- the harness decides whether to answer, clarify, specify, execute, or verify
- the harness automatically applies the smallest valid amount of process
- the user only needs to intervene when:
  - ambiguity is materially unresolved
  - approval is required by policy
  - the harness reaches a blocked state
  - the user explicitly overrides the default path

## Default Automatic Behaviors

### 1. Direct Answer

If the request is informational and non-executive:

- answer directly
- do not create `WorkSpec`
- do not create `TaskGraph`

### 2. Direct Execute

If the request is small, low-risk, and unambiguous:

- execute directly
- still materialize a lightweight `WorkSpec`
- still materialize a lightweight `TaskGraph`
- verify before claiming completion

Default heuristic:

- prefer this only for 1-file local fixes with clear acceptance

### 3. Clarify First

If the request is ambiguous:

- ask the minimum number of clarifying questions needed
- do not force full planning unless ambiguity persists

### 4. WorkSpec Generation

If the request is broad, risky, or drift-prone:

- automatically generate a `WorkSpec`
- use it as the execution contract

This should also be the default when the request:

- touches auth, deployment, permissions, or other high-risk domains
- spans multiple areas of the codebase
- is ambiguous enough that clarification changes implementation shape
- requires concrete confirmation before safe execution

### 5. TaskGraph Materialization

If any execution is going to happen:

- represent it as task state
- this may be explicit or lightweight, but the harness must know what remains unfinished

### 6. Verification

If implementation occurred:

- verification must happen automatically according to policy
- completion may not rely on user asking for verification

## User Override Model

The user may override the automatic path by explicitly asking for:

- direct execution
- planning/specification first
- explanation only
- reduced or increased rigor

But:

- overrides may not weaken the core completion semantics below project policy

## Minimal Automation Contract

The harness should automatically decide:

1. whether to execute or clarify
2. whether `WorkSpec` is necessary
3. whether the request needs decomposition
4. whether verification is required before completion
5. whether a `CompletionDecision` permits termination

The user should not have to manually say:

- "now make a spec"
- "now make tasks"
- "now verify"
- "now decide whether completion is valid"
- "now decide whether this is direct execute or spec-first"

unless they want to change the default path.

## Anti-Patterns

- requiring the user to explicitly invoke every stage
- always forcing planning before any work
- skipping clarification because the user did not explicitly ask for it
- skipping verification because the user did not explicitly ask for it
