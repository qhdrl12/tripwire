---
name: tripwire
description: Context-first, generator-first workflow for recurring or high-stakes work. Use when the user wants a reusable harness, workflow automation, repeated artifact generation, stronger planning before implementation, multi-step critique, or a human-readable tech report.
---

# Tripwire

Use this skill when the task should be treated as a repeatable workflow instead of a one-off output.

## Core Behavior
- Build context before implementation.
- If the output is likely to recur, improve the generator instead of repeatedly hand-editing results.
- Keep planning, implementation, critique, and reporting explicit when the work is substantial.

## Quick Workflow
1. Build a short execution brief.
2. Decide whether the task is one-off or recurring.
3. If recurring, identify what should be improved:
   - prompt
   - command
   - script
   - template
   - reference note
   - reporting format
4. Implement the smallest bounded unit.
5. Validate.
6. Critique.
7. Write a tech report if the work is non-trivial.

## When To Load References
- For workflow details, read `references/workflow.md`.
- For tech-report structure, read `references/reporting.md`.
- For the embedded hybrid harness reference, use `assets/reference/hybrid-agent-harness-design/`.

## Embedded Reference Pack
- The installable package includes a full embedded reference workspace under `assets/reference/hybrid-agent-harness-design/`.
- Use it when the user wants to adopt, port, review, or bootstrap the canonical agent harness in another project.

## Plugin Engine
- When this skill is loaded through the Claude Code plugin, the plugin can add automatic request classification, risky tool guards, and stop-time verification.
- The plugin runtime may also expose helper agents such as `tripwire:specifier`, `tripwire:verifier`, and `tripwire:risk-reviewer`.

## High-Stakes Rule
If the task is financial, medical, legal, auth, deployment, or production automation:
- fail closed on missing evidence
- surface assumptions explicitly
- require validation before claiming completion
- always include risk language in the report
