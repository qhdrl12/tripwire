# Next-Step Guidance

Generated: 2026-03-15

## Goal

Define how the harness should suggest the next best user-visible action after meaningful progress.

This is a continuity feature, not a completion rule.

## Why This Matters

Good harnesses do more than stop at a result.
They also reduce user coordination cost by saying what should happen next.

This is especially useful when:

- the request is partially complete but stable
- the request reached a valid terminal state
- the harness is blocked and needs a specific input
- the harness revised understanding and needs a contract update

## Core Rule

After a stable intermediate or terminal state, the harness should provide:

- current state
- why that state was reached
- the best next action

Format is host-dependent, but semantics should stay stable.

## When To Suggest A Next Step

Suggest next steps after:

- interview or clarification completion
- `WorkSpec` creation or revision
- successful implementation
- blocked state
- failure with recoverable path
- verification completion

## When Not To Suggest A Next Step

Do not offer vague or generic suggestions like:

- "let me know if you need anything else"
- "we can continue later"
- "maybe run more checks"

Suggestions must be:

- specific
- low-ambiguity
- grounded in current runtime state

## Suggestion Categories

### Spec Progression

Examples:

- generate `WorkSpec`
- revise `WorkSpec`
- confirm missing acceptance criteria

### Execution Progression

Examples:

- execute active `TaskGraph`
- run verification
- review unresolved warnings

### Recovery

Examples:

- provide missing config
- approve a risky action
- resolve a conflicting constraint

### Closure

Examples:

- record completion
- hand off summary
- start the next project-local phase

## Output Contract

The harness should conceptually emit:

```yaml
next_step:
  available: true
  category: execution_progression
  reason: "Implementation succeeded but semantic verification has not run"
  action: "Run semantic verification against WorkSpec ws_001"
  auto_executable: false
```

This can be implemented as a lightweight runtime object or host-local output shape.
It does not need to be part of the minimal core contract set.

## Rules

- next-step guidance must not override completion semantics
- next-step guidance must not hide uncertainty
- next-step guidance should be singular when one option is clearly best
- next-step guidance may list 2-3 options only when tradeoffs are real

## Host Adapter Rule

Hosts may customize:

- phrasing
- UI layout
- command syntax

Hosts may not change:

- whether the suggestion is advisory
- the requirement that it reflect actual runtime state
