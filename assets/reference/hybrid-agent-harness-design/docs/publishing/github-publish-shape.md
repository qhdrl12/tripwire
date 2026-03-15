# GitHub Publish Shape

Generated: 2026-03-15

## Goal

Define how this repository should be published so it remains a clear, reusable public reference.

## Canonical Publish Model

This repository should be published as:

- the canonical reference source
- not as an installed local skill directory
- not as a generated plugin output directory

## What Belongs In The Public Repo

- `README.md`
- `adr/`
- `docs/core/`
- `docs/flows/`
- `docs/hosts/`
- `docs/overlays/`
- `docs/architecture/`
- `schemas/`
- `plans/`

## What Should Be Generated Elsewhere

- Claude Code plugin package directories
- standalone install bundles
- tarball release artifacts
- embedded mirrored copies of the reference workspace

## Packaging Rule

If this reference is distributed as a skill or plugin:

- generate that package from this repository
- do not treat generated package trees as the source of truth

## Quick Adoption Rule

When applying this harness in another project, copy only:

- `docs/core/`
- `schemas/`
- `docs/flows/`
- `docs/hosts/`
- `docs/overlays/`
- `templates/project-overlay.template.md`

The full architecture and plans are useful reference, but they are not required for first adoption.

## Pre-Publish Reminder

Before publishing publicly, choose and add an explicit repository license.
