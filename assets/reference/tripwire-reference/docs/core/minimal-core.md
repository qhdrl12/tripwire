# Minimal Core

Generated: 2026-03-15

## Goal

Define the smallest canonical agent harness that this repository stands behind.

This is the normative Tier 0 boundary for public reference use.

## Core Claim

This harness is intentionally small.

It exists to ensure that an agent can:

- interpret a request
- clarify when needed
- execute against an explicit contract
- verify before claiming success
- terminate only through an explicit completion decision

It does not attempt to define a full agent platform.

## Required Contracts

The minimal core is:

1. `RequestInput`
2. `WorkSpec`
3. `TaskGraph`
4. `VerificationResult`
5. `CompletionDecision`

## Required Runtime Behaviors

The minimal runtime must preserve all of these:

- automatic intervention by default
- direct execute only as a lightweight contract path
- immutable `WorkSpec`
- explicit task state
- verification-backed completion
- explicit completion control
- guarded editing or equivalent edit safety

## What Is Not Tier 0

The following are useful, but not required for the minimal harness:

- event store
- resumable sessions
- background workers
- rich category routing
- plugin ecosystems
- dashboards
- next-step UX layers

## Core Invariants

- no contract-free execution path
- no silent goal mutation
- no completion based only on agent self-assertion
- no weakening of completion semantics by host or project overlay
- no required implementation path without verification

## Reading Order

If you are adopting this repository in another project, start here:

1. this file
2. `schemas/`
3. `docs/flows/`
4. `docs/hosts/`
5. `docs/overlays/`
