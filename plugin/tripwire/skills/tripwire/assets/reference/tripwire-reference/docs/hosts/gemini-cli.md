# Gemini CLI Adapter

Generated: 2026-03-15

## Role

Gemini CLI should be treated as another thin execution host.
It may differ from Claude Code or OpenCode in workflow affordances, but it should still preserve the same harness semantics.

## Adapter Strategy

- keep the runtime flow identical at the contract level
- map Gemini CLI capabilities to the same categories and event model
- use it as an alternative execution surface, not a separate architecture

## Best Fit

- category-specific reasoning where Gemini performs well
- alternative provider execution path
- CLI-driven research or implementation tasks

## Risk

The main risk is adapter drift:

- changing flow semantics because the host feels different

Avoid that by enforcing:

- same WorkSpec rules
- same verification stages
- same terminal states
- same event families
