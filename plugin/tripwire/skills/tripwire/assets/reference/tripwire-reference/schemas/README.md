# Schemas

Generated: 2026-03-15

This directory contains the canonical contracts for the minimal hybrid agent harness.

## Contract Order

The expected runtime relationship is:

1. `request-input.schema.yaml`
2. `work-spec.schema.yaml`
3. `task-graph.schema.yaml`
4. `verification-result.schema.yaml`
5. `completion-decision.schema.yaml`

## Purpose Of Each Contract

- `request-input`
  - minimal host-agnostic intake object
- `work-spec`
  - immutable execution contract
- `task-graph`
  - executable decomposition contract
- `verification-result`
  - structured verification evidence and verifier-local outcome
- `completion-decision`
  - canonical completion-control output and terminal-state decision

`WorkSpec` and `TaskGraph` may be materialized in lightweight or full form.
There is no contract-free execution path in the canonical harness.

Optional higher-tier observability material lives outside this directory.
