# Claude Code Adapter

Generated: 2026-03-15

## Role

Claude Code is a high-capability plugin host with strong support for:

- commands
- hooks
- skills
- MCP servers
- session-aware workflows

It should be treated as a rich adapter layer, not as the core harness definition.

## Adapter Strategy

- keep domain logic in core
- expose flow through commands and skills
- use hooks only to translate host events into domain commands
- use MCP for persistent or structured runtime operations

## Best Fit

Claude Code is a good primary host for:

- interview/spec workflows
- structured execution sessions
- background job polling
- rich verification feedback

## Do Not Put In Adapter

- WorkSpec semantics
- event taxonomy
- routing policy
- verification rules

Those belong in the core reference model.

## Good Adapter Responsibilities

- command surface like `interview`, `plan`, `run`, `status`
- hook translation for session lifecycle
- MCP tool exposure
- concise UX for progress and escalation

## Risk

Claude Code makes it tempting to overgrow hooks and skills into core architecture.
Resist that.
