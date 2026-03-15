# Hybrid Agent Harness Build Plan

Generated: 2026-03-15

## Problem

Build a hybrid agent harness that combines:

- spec-first clarity and evaluability
- execution-first autonomy and throughput
- persistent runtime state
- reliable edit and verification infrastructure

The goal is not to reproduce every feature from existing projects.
The goal is to produce a smaller, more coherent system that is easier to reason about and extend.

## Context Used

This plan is based on the comparative analysis of:

- `Q00/ouroboros`
- `code-yeongyu/oh-my-openagent`

Key conclusions driving the plan:

- `ouroboros` contributes the strongest ideas around immutable spec, event-sourcing, and evaluation
- `oh-my-openagent` contributes the strongest ideas around orchestration runtime, routing, background tasks, and edit reliability
- both systems become risky where runtime policy is split across too many overlapping layers

## Build Strategy

Use a staged build with hard validation gates.

Do not start with:

- dozens of agents
- a giant hook system
- a plugin marketplace
- many host-specific abstractions

Start with:

- one domain contract
- one execution loop
- one reliable edit path
- one verification pipeline
- one completion decision path

## Delivery Model

### Phase 0: Architectural Freeze

Goal:

- freeze the system boundaries before writing runtime code

Deliverables:

- architecture doc
- `WorkSpec` schema
- `CompletionDecision` schema
- host boundary definition

Exit criteria:

- every subsystem has explicit responsibility
- spec mutations require versioning
- host layer is adapter-only

### Phase 1: Core Domain Skeleton

Goal:

- build host-agnostic core packages

Implement:

- `intent/`
- `spec/`
- `planning/`
- `verification/`
- `completion/`
- `shared/`

Artifacts:

- `WorkSpec` schema
- `TaskGraph` schema
- `VerificationResult` schema
- `CompletionDecision` schema

Validation:

- unit tests on all schema transformations
- snapshot tests for serialized objects

### Phase 2: Spec and Execution MVP

Goal:

- execute against lightweight and full contracts safely

Implement:

- intent gateway
- lightweight/full `WorkSpec` materialization
- lightweight/full `TaskGraph` materialization
- bounded execution loop
- completion controller

Validation:

- direct execute as lightweight contract
- full spec execution path
- completion decision consistency

### Phase 3: Durable Runtime Expansion

Goal:

- make runtime resumable when needed

Implement:

- append-only event store
- session repository
- job repository
- read-model projections

Decisions:

- keep interview rounds bounded by usefulness, not philosophy
- make ambiguity score explainable by component

Validation:

- replay test from empty state
- restart/resume integration test
- projection consistency test

### Phase 4: Rich Execution Expansion

Goal:

- expand orchestration only after core semantics are stable

Implement:

- planner
- category router
- coordinator
- sync task path
- background task path
- result collector

MVP categories:

- `quick-fix`
- `code-implementation`
- `deep-research`
- `verification`

Validation:

- single-task execution
- parallel independent tasks
- retry with bounded attempts
- background completion and merge

### Phase 5: Guarded Tooling

Goal:

- make file mutation reliable enough for autonomous execution

Implement:

- read with line anchors
- hash-anchored edit
- path guard
- write-existing-file guard
- diff capture

Validation:

- stale-line rejection test
- concurrent edit conflict test
- diff integrity test

### Phase 6: Verification Pipeline

Goal:

- reject false completion

Implement:

- mechanical verification
- semantic verification against `WorkSpec`
- consensus trigger rules

Important:

- consensus is conditional, not always-on
- semantic verification must produce explainable failure reasons

Validation:

- passing path
- failing mechanical path
- failing semantic path
- consensus escalation path

### Phase 7: Host Adapter

Goal:

- expose the core through one host cleanly

Recommendation:

- build one primary plugin adapter first
- keep CLI adapter for testability and local debugging

Implement:

- command bridge
- hook/event translation
- tool registration
- progress/status command

Rule:

- hooks must not contain business logic
- hooks call core services

Validation:

- smoke test from host event to domain command
- degraded mode test when optional services are missing

### Phase 8: Operator UX

Goal:

- make the harness inspectable

Implement:

- health command
- active session status
- progress report
- recent event report
- verification summary

Nice later:

- TUI timeline
- drift graph
- category/model selection trace

## Recommended Initial Milestones

### Milestone 1: Spec Integrity

Ship:

- brownfield-aware interview
- `WorkSpec` persistence
- spec revision model

Success means:

- user request can become durable contract

### Milestone 2: Reliable Execution

Ship:

- task graph
- router
- coordinator
- background task execution

Success means:

- harness can finish bounded work with resumable state

### Milestone 3: Safe Autonomy

Ship:

- hash edit
- guards
- staged verification

Success means:

- harness can act more autonomously without collapsing reliability

### Milestone 4: Host Integration

Ship:

- plugin adapter
- commands
- status UX

Success means:

- system is usable in the target host environment

## Suggested Order of Implementation

1. `WorkSpec` schema
2. `CompletionDecision` schema
3. spec engine
4. planner and task graph
5. coordinator
6. guarded edit tool
7. verification pipeline
8. event model
9. event store
10. router
11. background runtime
12. plugin adapter

This order freezes completion semantics first and delays optional orchestration complexity.

## Proposed Module Ownership

```text
intent/         request classification and entry decisions
spec/           interview, ambiguity, WorkSpec, revisions
planning/       task decomposition and graph generation
routing/        category resolution and model/tool bundle selection
agents/         prompt and agent-role definitions only
background/     async workers, polling, collection, retry
tools/          guarded file/system/doc/web tools
verification/   mechanical, semantic, consensus
events/         event definitions, store, repositories
views/          derived read models
host/plugin/    host adapters, commands, hooks
```

## Technical Decisions

### Decision 1: Immutable WorkSpec

Reason:

- protects goal integrity
- enables drift measurement
- separates product decisions from runtime retries

### Decision 2: Completion Before Durability

Reason:

- terminal-state consistency is harder to retrofit than runtime durability

### Decision 3: Small Agent Set

Reason:

- avoid prompt sprawl and routing ambiguity

Recommended starting set:

- `Prompter`
- `Coordinator`
- `Worker`
- `Researcher`
- `Verifier`

### Decision 4: Category-based Routing

Reason:

- allows model changes without rewriting agent identity

### Decision 5: Thin Hook Layer

Reason:

- prevents host protocol from dominating core design

## Validation Per Phase

### Unit Validation

- schema parsing
- event serialization
- routing decision logic
- ambiguity scoring
- consensus trigger logic

### Integration Validation

- interview to spec
- spec to task graph
- task graph to execution
- execution to verification
- restart to recovery

### End-to-End Validation

- greenfield feature task
- brownfield bugfix task
- interrupted task resume
- high-risk task triggering escalation

## Risks

### Risk: Overbuilding before MVP

Symptoms:

- too many agents
- too many categories
- too many host integrations

Mitigation:

- freeze MVP boundary
- reject features without measurable reliability gain

### Risk: Runtime policy spread across prompts, hooks, and tools

Mitigation:

- keep policy in domain services
- treat prompts as workers, not authorities

### Risk: Silent degraded operation

Mitigation:

- add startup diagnostics
- add health command
- expose degraded components in status output

### Risk: Verification too expensive

Mitigation:

- stage verification
- trigger consensus conditionally
- cache reusable check results

## Recommended MVP Scope

### In

- one host plugin
- CLI debug mode
- immutable `WorkSpec`
- lightweight and full `TaskGraph`
- hash-anchored edit
- mechanical and semantic verification
- explicit completion decision

### Out

- event store
- background workers
- routing taxonomy freeze beyond immediate needs
- giant plugin ecosystem
- many planner personas
- dozens of categories
- full TUI dashboard
- dynamic skill hot-reload complexity
- complex OAuth provider mesh

## Changes Proposed

- adopt a contract-driven architecture instead of prompt-driven orchestration
- treat direct execute as a lightweight contract path
- defer resumability and background orchestration until core completion semantics are stable
- make verification a staged pipeline instead of a best-effort finale

## Human Study Topics

- event-sourced orchestration patterns
- immutable workflow contracts
- safe autonomous editing techniques
- separation of host protocol and domain logic
- calibration of semantic verification
- tradeoffs between routing power and operational complexity

## Recommended Next Action

Start with a repository skeleton and implement only these three vertical slices:

1. `intent -> WorkSpec`
2. `WorkSpec -> task graph -> coordinator`
3. `coordinator -> guarded edit -> verification`

If those three slices work end-to-end, the harness has a sound foundation.
If they do not, adding more agents or more hooks will only hide architectural weakness.

## Remaining Risks

- exact host target is still unstated, so plugin adapter details remain provisional
- model/provider matrix is intentionally unspecified at this phase
- consensus verification policy will need empirical tuning once real tasks exist
