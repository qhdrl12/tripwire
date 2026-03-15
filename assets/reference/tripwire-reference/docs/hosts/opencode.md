# OpenCode Adapter

Generated: 2026-03-15

## Role

OpenCode is an orchestration-friendly host with strong plugin and hook integration.

It is especially suitable for:

- category-routed subagents
- background execution
- tool/runtime interception
- aggressive workflow automation

## Adapter Strategy

- use OpenCode for runtime ergonomics
- keep the harness contract independent from OpenCode-specific plugin APIs
- let category routing map cleanly into subagent execution

## Best Fit

- background worker UX
- task delegation
- tool guards
- edit safety enhancements

## Risk

OpenCode-style hooks can easily become policy spaghetti.

Prevent this by:

- keeping the plugin layer thin
- making core services authoritative
- treating hooks as translators, not decision engines
