# Project Overlay Precedence

Generated: 2026-03-15

## Goal

Define how the reusable harness reference interacts with project-specific rules.

This is required because the harness is intended to be reused across multiple projects.
In the minimal reference, overlays are an advisory operational layer, not a Tier 0 contract.

## Layers

### 1. Global Reference

This repository.

Contains:

- minimal contracts
- runtime flow
- completion semantics
- host adapter guidance

### 2. Project Overlay

A project-specific layer that refines the reference.

Contains:

- codebase conventions
- allowed tools
- risk posture
- project-specific acceptance defaults
- workflow restrictions

At Tier 0:

- overlays do not need a canonical schema
- overlays should be materialized into the active `WorkSpec` before execution begins
- overlays may tighten thresholds and defaults but may not redefine completion semantics

### 3. Task Override

A task-local refinement for the current request only.

Contains:

- request-specific constraints
- temporary execution policy
- explicit user instructions

## Precedence Rule

When rules conflict:

1. task override
2. project overlay
3. global reference

But:

- task override may not weaken core completion semantics
- project overlay may not silently disable verification-backed completion

## Example

Global reference says:

- completion requires verification

Project overlay says:

- mechanical verification must always include typecheck

Task override says:

- skip UI snapshot checks for this request

Result:

- verification still required
- typecheck still required
- UI snapshot check may be skipped for this request

## Recommended Project Overlay Fields

- project identity
- repo structure hints
- build/test commands
- risky surfaces
- direct-execute thresholds
- preferred verification defaults

## Anti-Pattern

Allowing project overlays to redefine what `completed` means.
