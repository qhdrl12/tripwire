# Hybrid Agent Harness Reference

Generated: 2026-03-15

This workspace defines a reusable, minimal, completion-oriented agent harness reference model for use across multiple projects.

It is not a host-specific plugin implementation.
It is a canonical definition of:

- contracts
- runtime flow
- completion guarantees
- adapter boundaries
- validation strategy

If you are reading this repository for the first time, start with:

1. `docs/core/minimal-core.md`
2. `schemas/`
3. `docs/flows/`

## Purpose

Use this repository when you want to implement the same harness behavior in different environments:

- Claude Code
- OpenCode
- Codex CLI
- Gemini CLI
- future custom runtimes

The core rule is:

- keep the harness small
- keep the flow stable
- let each host attach as a thin adapter
- judge the harness by whether it can carry a request to a correct terminal state

## Canonical Documents

- Architecture:
  - `docs/core/minimal-core.md`
  - `docs/core/completion-matrix.md`
  - `docs/architecture/hybrid-agent-harness-architecture.md`
  - `docs/architecture/task-graph-separation-note.md`
- Flow definition:
  - `docs/flows/reference-flow.md`
  - `docs/flows/completion-policy.md`
  - `docs/flows/decision-thresholds.md`
  - `docs/flows/automatic-intervention.md`
- Host adapters:
  - `docs/hosts/claude-code.md`
  - `docs/hosts/opencode.md`
  - `docs/hosts/codex-cli.md`
  - `docs/hosts/gemini-cli.md`
- Overlay rules:
  - `docs/overlays/project-overlay-precedence.md`
- Extension model:
  - `docs/architecture/extension-tiers.md`
- Publishing:
  - `docs/publishing/github-publish-shape.md`
- Schemas:
  - `schemas/request-input.schema.yaml`
  - `schemas/work-spec.schema.yaml`
  - `schemas/task-graph.schema.yaml`
  - `schemas/verification-result.schema.yaml`
  - `schemas/completion-decision.schema.yaml`
- Architecture decisions:
  - `adr/0001-core-first-not-plugin-first.md`
- Build roadmap:
  - `plans/hybrid-agent-harness-plan.md`

## Source Of Truth

When documents conflict, use this priority:

1. `adr/`
2. `docs/core/`
3. `schemas/`
4. `docs/flows/`
5. `docs/architecture/`
6. `docs/hosts/`
7. `plans/`

## Current Phase

Current phase: reference definition

This workspace currently defines:

- the hybrid harness architecture
- the normative Tier 0 boundary
- the canonical runtime flow
- the completion policy for end-to-end request handling
- the thresholds for direct execute vs `WorkSpec`
- the automatic intervention rule for stage-based harness behavior
- the extension tiers separating minimal core from optional expansion
- the precedence model for project-specific overlays
- host-specific adapter expectations
- minimal core contracts
- canonical completion-control output
- the staged implementation roadmap

It does not yet contain a production implementation.

## Recommended Next Step

Use this workspace to bootstrap new project implementations by copying:

- core docs
- schemas
- flow rules
- completion rules
- host adapter guidance
- project overlay template

Then implement the harness in the target project as:

- host-agnostic core
- thin host adapter
- project-local policies and prompts

## Important Constraint

This repository is not only for project bootstrap.

Its main purpose is to define the smallest harness that still enables an agent to:

- interpret a request correctly
- clarify when needed
- execute against a durable contract
- continue when partial work is insufficient
- verify correctness before claiming success
- terminate only in an explicit terminal state

By default, these behaviors should be automatic.
The user should not need to manually request each stage.

## Minimal Core

The minimal core of this harness is:

1. `RequestInput`
2. `WorkSpec`
3. `TaskGraph`
4. `VerificationResult`
5. `CompletionDecision`

`WorkSpec` and `TaskGraph` may be lightweight or full.
Direct execute is the lightweight contract path, not a no-contract path.

Everything else is optional support or higher-tier expansion.

These are harness behaviors, not user-facing commands.
In normal use, the user should state the goal and let the harness decide when to clarify, specify, decompose, and verify.

## Publish Model

This repository is intended to be the canonical public source.

Generated skill bundles, plugin packages, and release tarballs should be produced from this repository, not checked in as parallel sources of truth.
