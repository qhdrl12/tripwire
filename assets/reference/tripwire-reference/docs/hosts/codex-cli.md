# Codex CLI Adapter

Generated: 2026-03-15

## Role

Codex CLI is a strong execution-oriented environment.
It is less naturally plugin-centric than Claude Code or OpenCode, but it is a strong host for:

- direct task execution
- local tool usage
- disciplined code changes
- CLI-driven workflows

## Adapter Strategy

- expose the reference harness through CLI commands
- keep state and policy in the core runtime
- map Codex-specific strengths to execution and verification paths

## Best Fit

- coordinator and worker execution
- guarded edit tooling
- mechanical verification
- local batch or iterative task loops

## Risk

If the design assumes plugin-native hooks, Codex integration becomes second-class.

To avoid that:

- define all contracts in host-agnostic form
- let Codex CLI call core runtime commands directly
- avoid assuming slash-command or hook semantics in the core flow
