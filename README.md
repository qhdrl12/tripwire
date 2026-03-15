# tripwire

Minimal control-oriented agent harness for Claude Code style workflows.

This repository follows the Claude Code plugin architecture described in the official plugin docs:

- plugin manifest at `.claude-plugin/plugin.json`
- plugin skill content under `skills/`
- agents under `agents/`
- hooks under `hooks/`
- hook command scripts under `scripts/`

This repository is the source tree for:

- the reusable `tripwire` skill
- a Claude Code plugin install target under `plugin/tripwire/`
- embedded reference material under `assets/reference/hybrid-agent-harness-design/`

## What It Does

- classifies requests into `direct_execute` or `spec_first`
- blocks risky or premature tool use
- records verification evidence after mutations
- blocks stop when completion evidence is missing
- exposes helper agents for spec clarification, verification, and risk review

## Source Of Truth

The root skill content is canonical:

- `SKILL.md`
- `references/workflow.md`
- `references/reporting.md`

The Claude Code plugin tree under `plugin/tripwire/` is a packaging target synchronized from this source via:

- `scripts/sync_claude_code_plugin.sh`

Do not edit the synchronized plugin tree by hand unless you intentionally want to change the install target itself.

## Installation Modes

Plugin mode, matching the official Claude Code plugin layout:

```bash
claude --plugin-dir ./plugin/tripwire
```

Standalone skill mode:

- use `SKILL.md`
- use `references/`
- use `assets/reference/hybrid-agent-harness-design/`
- copy them into your standalone Claude/Codex skill location if you want a non-plugin setup

## Validation

Run the deterministic validation suite:

```bash
python3 scripts/validate_plugin_engine.py
```

This validates:

- direct request classification
- spec-first request classification
- verification evidence recording
- spec-first edit guard behavior

For plugin manifest validation:

```bash
claude plugins validate plugin/tripwire
```

## Packaging

Build a Claude Code plugin bundle:

```bash
scripts/build_claude_code_plugin_bundle.sh
```

`dist/` is treated as generated output and is not part of the repository source of truth.
