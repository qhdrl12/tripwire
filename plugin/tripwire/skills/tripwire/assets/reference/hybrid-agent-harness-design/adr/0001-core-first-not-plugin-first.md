# ADR 0001: Core-First, Not Plugin-First

Date: 2026-03-15

## Status

Accepted

## Context

The harness must be reusable across multiple host environments:

- Claude Code
- OpenCode
- Codex CLI
- Gemini CLI

A plugin-first architecture would optimize for one host's UX, but would make the harness definition itself hostage to that host's concepts.

## Decision

The hybrid agent harness will be defined as:

- host-agnostic core contracts
- host-agnostic runtime flow
- thin host adapters

Plugin systems, hooks, slash commands, and MCP bindings are adapter concerns, not core architecture concerns.

## Consequences

### Positive

- better portability across hosts
- lower risk of hook-specific architecture drift
- clearer contract boundaries
- easier testability through CLI/core execution paths

### Negative

- plugin-native ergonomics arrive later
- some hosts may support richer UX than the core model exposes initially
- adapters must be designed carefully to avoid behavioral drift

## Rule

No core contract may depend on:

- hook ordering
- slash command syntax
- plugin-specific handler names
- host-specific tool lifecycle semantics

Those may exist in adapters only.
