# Hybrid Agent Harness Architecture

Generated: 2026-03-15

## Problem

We want a hybrid agent harness that combines:

- `ouroboros` strengths:
  - specification-first workflow
  - ambiguity reduction before execution
  - immutable task contract
  - event-sourced runtime state
  - explicit evaluation gates
- `oh-my-openagent` strengths:
  - aggressive multi-agent orchestration
  - category-based model routing
  - background execution
  - hash-anchored editing
  - skill-embedded tool and MCP loading

The target is not to merge both codebases. The target is to produce a cleaner third architecture with stronger separation of concerns.

## Design Thesis

The harness should be built around two engines with a strict contract between them:

1. `Intent/Spec Engine`
   - clarifies user intent
   - explores codebase context
   - reduces ambiguity
   - emits an immutable `WorkSpec`
2. `Execution Engine`
   - plans and delegates work against that `WorkSpec`
   - executes with tools, agents, and background tasks
   - continuously verifies progress and correctness

This separation prevents a common failure mode in agent harnesses:

- planning logic leaks into execution prompts
- execution drift mutates the original goal
- runtime retries become indistinguishable from product decisions

This harness must therefore optimize not for “good first output”, but for “correct terminal completion”.
It should achieve that with the smallest viable set of components.

This document describes the full reference architecture.
Not every subsystem below belongs to the minimal Tier 0 harness.
For the normative public boundary, start with `docs/core/minimal-core.md`.

## Core Principles

### 1. Contract-first, not prompt-first

Prompts are implementation detail. The stable interface is the spec object.

### 2. Structured runtime state, not chat-history runtime

Important state must not depend on raw chat history.
Durable event-sourced persistence is a higher-tier expansion, not a Tier 0 requirement.

### 3. Delegate by capability, not by brand/model

Agents ask for categories like `deep-research`, `code-implementation`, `ui-visual`, `verification`.
The harness resolves category to model/provider/tool bundle.

### 4. Verification is a pipeline, not a single final step

Mechanical, semantic, and consensus validation should exist as separate gates.

### 5. Editing reliability is infrastructure

Hash-anchored edits, workspace-aware guards, and pre/post tool validation are not optional.

### 6. Completion before convenience

If a feature does not materially improve request completion quality, it should not be in the minimal core.

### 7. Observability beats magic

The harness must expose:

- what intent was inferred
- which spec version is active
- why a model/category was selected
- why a retry or escalation happened
- why completion was accepted

### 8. Completion is a first-class runtime responsibility

The harness exists to help an agent process a request to a valid terminal state.

That means:

- incomplete work is not success
- partial implementation is not success unless policy explicitly allows it
- vague “done” signals from the agent are not success
- terminal state must be supported by verification or explicit escalation

## Top-Level Architecture

The diagram below represents the full reference system, including optional higher-tier expansions such as durable registries, background workers, and event stores.

```text
User Request
   |
   v
+----------------------+
| Intent Gateway       |
| classify / clarify   |
+----------------------+
   |
   v
+----------------------+
| Spec Engine          |
| interview / explore  |
| ambiguity scoring    |
| WorkSpec generation  |
+----------------------+
   |
   v
+----------------------+
| WorkSpec Registry    |
| immutable versions   |
| event links          |
+----------------------+
   |
   v
+----------------------+
| Execution Engine     |
| planner / router     |
| delegation / tools   |
+----------------------+
   |
   +-------------------+
   |                   |
   v                   v
+----------------+  +------------------+
| Background     |  | Foreground       |
| workers        |  | coordinator      |
+----------------+  +------------------+
   |                   |
   +---------+---------+
             |
             v
+----------------------+
| Verification Engine  |
| mechanical           |
| semantic             |
| consensus/escalation |
+----------------------+
   |
   v
+----------------------+
| Event Store + Views  |
| jobs / sessions      |
| progress / drift     |
+----------------------+
```

## Recommended Subsystems

### A. Intent Gateway

Purpose:

- classify request intent before execution
- decide whether to answer, clarify, plan, or execute
- avoid literal prompt-following mistakes

Responsibilities:

- detect request mode:
  - `answer`
  - `research`
  - `specify`
  - `implement`
  - `debug`
  - `refactor`
- estimate ambiguity severity
- check if existing `WorkSpec` can be reused

Output:

```yaml
intent:
  mode: implement
  ambiguity: high
  requires_spec: true
  requires_codebase_scan: true
  confidence: 0.83
```

### B. Spec Engine

Purpose:

- convert vague intent into a durable `WorkSpec`

Key features to borrow:

- from `ouroboros`: interview loop, ambiguity scoring, brownfield exploration
- from `oh-my-openagent`: context-sensitive planning posture and fast discovery

Recommended flow:

1. bootstrap codebase scan
2. run targeted interview
3. score ambiguity
4. gather constraints and acceptance criteria
5. emit immutable `WorkSpec`

`WorkSpec` draft:

```yaml
work_spec:
  id: ws_20260315_001
  parent_id: null
  mode: brownfield
  user_goal: "Build hybrid harness MVP"
  spec_level: full
  clarified_goal: "Implement a host-agnostic hybrid harness with immutable spec, structured task state, and staged verification"
  constraints:
    - plugin-compatible
    - host-agnostic core
    - resumable jobs
  acceptance_criteria:
    - can interview and emit WorkSpec
    - can execute tasks against WorkSpec
    - can resume jobs after restart
    - can verify outputs through 3 stages
  codebase_context:
    patterns: []
    dependencies: []
    workspace_paths: []
  execution_policy:
    risk_level: medium
    approval_mode: guarded
    model_budget: balanced
  verification_policy:
    mechanical: required
    semantic: required
    consensus: conditional
```

### C. WorkSpec Registry

Tier:

- Tier 2 expansion

Purpose:

- persist immutable spec versions
- link runtime jobs to spec versions
- prevent silent goal mutation

Why this matters:

- execution retries should not rewrite user intent
- plan revisions should produce `WorkSpec v2`, not mutate `v1`

Data model:

- `work_specs`
- `spec_revisions`
- `spec_links`
- `spec_materializations`

### D. Execution Engine

Purpose:

- turn one `WorkSpec` into executable task graphs

Recommended internal split:

1. `Planner`
   - convert `WorkSpec` into task graph
   - identify parallelizable work
2. `Router`
   - choose category and tool bundle
3. `Coordinator`
   - manage foreground execution
   - spawn background workers
4. `Continuation Controller`
   - detect idle/incomplete state
   - enforce completion or escalate

Borrowed ideas:

- from `oh-my-openagent`: category routing, background tasks, continuation enforcement
- from `ouroboros`: acceptance-criteria decomposition and session state

### E. Agent Layer

Tier:

- Tier 3 expansion

Recommended agent set:

- `Prompter`
  - interviews and clarifies requirements
- `Architect`
  - builds task graph from `WorkSpec`
- `Coordinator`
  - main foreground agent
- `Worker`
  - focused implementation agent
- `Researcher`
  - docs/web/code search agent
- `Verifier`
  - evaluates artifacts against `WorkSpec`
- `Critic`
  - escalation and contradiction finder

Important design choice:

- agent identity should be stable
- model assignment should be dynamic

Bad:

- `GPT agent`, `Claude agent`

Good:

- `Worker(category=code-implementation)`
- `Researcher(category=deep-research)`

### F. Routing Layer

Tier:

- Tier 3 expansion

Recommended routing dimensions:

- complexity
- risk
- modality
- latency sensitivity
- need for determinism

Example categories:

- `quick-fix`
- `code-implementation`
- `deep-research`
- `architecture`
- `verification`

Specific category taxonomies should not be treated as frozen core unless separately canonized.

Resolution example:

```yaml
category_resolution:
  category: deep-research
  preferred_model_family: frontier_reasoner
  fallback_chain:
    - provider_a/model_x
    - provider_b/model_y
    - provider_c/model_z
  tools:
    - web_search
    - docs_search
    - code_search
```

### G. Tooling Layer

Recommended tools for MVP:

- `read`
- `write`
- `hash_edit`
- `grep`
- `glob`
- `bash`
- `docs_search`
- `web_search`
- `delegate_task`
- `job_wait`

Non-negotiable safeguards:

- hash-anchored edit path
- existing-file guard
- path/workspace guard
- post-edit diff generation
- command permission policy

### H. Background Runtime

Tier:

- Tier 3 expansion

Purpose:

- run independent research or subtask execution without bloating foreground context

Minimum capabilities:

- spawn worker
- session tracking
- result polling
- cancellation
- continuation
- retry with bounded backoff

Recommended invariant:

- background worker output must return as structured artifacts, not raw chat blobs

Example:

```yaml
background_result:
  task_id: bg_17
  status: completed
  summary: "Found 3 auth patterns in codebase"
  artifacts:
    - type: finding
      path: src/auth/*
      note: "JWT middleware already exists"
```

### I. Verification Engine

Three-stage verification:

1. `Mechanical`
   - lint
   - typecheck
   - tests
   - format/build
2. `Semantic`
   - compare result against `WorkSpec`
   - evaluate acceptance criteria coverage
   - detect drift
3. `Consensus`
   - only for high-risk or low-confidence outcomes

Trigger consensus when:

- semantic uncertainty is high
- code changed critical surfaces
- security/auth/deployment touched
- drift exceeds threshold

### J. Event Store and Read Models

Tier:

- Tier 2 expansion

Persist events, then build views.

Core event families:

- `intent.*`
- `spec.*`
- `plan.*`
- `task.*`
- `job.*`
- `tool.*`
- `verification.*`
- `drift.*`
- `session.*`

This taxonomy is expansion material, not part of the Tier 0 schema set.

Recommended read models:

- `session_status_view`
- `job_progress_view`
- `active_spec_view`
- `verification_summary_view`
- `drift_alert_view`

## Runtime Flow

```text
1. User request enters Intent Gateway
2. Gateway decides:
   - answer directly
   - clarify
   - generate/update WorkSpec
   - execute existing WorkSpec
3. Spec Engine emits immutable WorkSpec
4. Planner derives task graph
5. Router assigns categories and tool bundles
6. Coordinator executes:
   - foreground critical path
   - background independent tasks
7. Tool layer performs guarded edits and reads
8. Verification runs in stages
9. Completion controller emits canonical completion decision
10. If incomplete:
   - continue
   - retry
   - escalate
   - mint revised WorkSpec
```

The runtime should assume that premature stopping is a normal failure mode and design against it explicitly.

## Separation of Concerns

This is the key architectural rule:

- `Spec Engine` may decide what should happen
- `Execution Engine` may decide how to accomplish it
- `Verification Engine` may decide whether it counts as complete

None of the three should directly mutate the others' canonical state.

A fourth concern must also remain explicit:

- `Completion Control` decides whether work may terminate, continue, or escalate

This prevents “agent says it is done” from becoming the de facto completion rule.

## Recommended Repository Shape

```text
hybrid-harness/
├── docs/
│   └── architecture/
├── reports/tech/
├── src/
│   ├── intent/
│   ├── spec/
│   ├── planning/
│   ├── routing/
│   ├── agents/
│   ├── tools/
│   ├── background/
│   ├── verification/
│   ├── events/
│   ├── views/
│   ├── host/
│   │   ├── plugin/
│   │   └── cli/
│   └── shared/
├── skills/
├── hooks/
├── tests/
│   ├── unit/
│   ├── integration/
│   └── e2e/
└── schemas/
```

## Host Strategy

Use a layered host strategy:

- `core`: host-agnostic runtime
- `plugin adapter`: Claude/OpenCode/Codex style hosts
- `CLI adapter`: local debugging and batch execution

This avoids coupling the business logic to one host's hook protocol.

## Recommended MVP Boundary

Do not build the full dream first.

MVP should include only:

- intent gateway
- brownfield-aware spec generation
- immutable `WorkSpec`
- lightweight or full `TaskGraph`
- hash-anchored edit
- mechanical + semantic verification
- explicit completion control
- canonical completion decision

Defer:

- event store
- background worker spawning
- category-routed orchestration
- complex plugin ecosystems
- dynamic skill registries
- rich event taxonomies beyond execution needs
- TUI-first dashboards
- large agent taxonomies
- next-step UX layers in the core

## Major Risks

### Risk 1: Over-coupling planning and execution

Mitigation:

- enforce `WorkSpec` immutability
- version revisions explicitly

### Risk 2: Hook spaghetti

Mitigation:

- keep hook layer thin
- move policy into core services
- hooks only translate host events into domain commands

### Risk 3: Silent fail-open behavior

Mitigation:

- add health report and startup diagnostics
- emit warnings as first-class events
- distinguish degraded mode from healthy mode

### Risk 4: Unbounded orchestration complexity

Mitigation:

- keep agent set small
- keep category set small
- force every subsystem to justify its statefulness

## What a Human Should Study

- immutable spec contracts
- event-sourced workflows for agent systems
- guarded editing protocols
- category-based routing vs model-specific prompting
- staged verification design
- host adapter boundaries

## Recommendation

The right hybrid harness is not:

- “Ouroboros plus more agents”
- “Oh My OpenAgent plus a planner”

The right minimal hybrid harness is:

- a small request input contract
- a contract-driven spec engine
- a lightweight-or-full task state model
- a guarded editing/tooling layer
- a completion controller
- a staged verification pipeline
- a canonical completion decision

That combination is the highest-leverage synthesis.
