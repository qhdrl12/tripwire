# Decision Thresholds

Generated: 2026-03-15

## Goal

Define when the harness should:

- answer directly
- execute directly
- generate a `WorkSpec`
- request clarification

This document exists to keep the harness small and operationally consistent.

## Core Rule

Do not generate a `WorkSpec` for every request.
Generate it only when doing so materially improves correctness.
There is no contract-free execute path in the canonical harness.

## Decision Matrix

### 1. Direct Answer

Use direct answer when all are true:

- user is asking for explanation, comparison, or analysis only
- no code or file mutation is requested
- no durable execution contract is needed

Example:

- "이 구조의 장단점이 뭐야?"

### 2. Direct Execute

Use direct execute when all are true:

- task is narrow
- ambiguity is low
- change scope is small
- failure risk is low

Operational heuristic:

- affects 1 file
- acceptance criteria can be stated in 1-2 lines
- no architecture change
- no auth/deployment/security sensitivity
- no missing requirement that would change implementation shape

Direct execute still means:

- create a lightweight `WorkSpec`
- create a lightweight `TaskGraph`
- run verification before completion

Example:

- "회원가입 mismatch 에러 문구만 고쳐줘"

### 3. Clarify First

Clarify before execution when any are true:

- the request has multiple reasonable interpretations
- the request omits a key success condition
- the request implies conflicting goals
- the request could mean either small fix or large redesign
- implementation cannot safely begin without confirming scope or expected outcome

Example:

- "인증 구조 좀 개선해줘"

### 4. Generate WorkSpec

Generate a `WorkSpec` when any are true:

- task spans multiple concerns
- task touches multiple areas of the codebase
- task touches architecture or workflow shape
- task requires explicit constraints
- task needs acceptance criteria to avoid drift
- task is risky or expensive to get wrong
- task will likely need continuation across turns
- the request is ambiguous enough to require structured clarification
- the request needs concrete confirmation before implementation can start

Operational heuristic:

- affects 3+ files or multiple layers
- requires staged validation
- likely background work or decomposition
- requires preserving intent across retries
- touches auth, deployment, permissions, or other high-risk domains

Example:

- "관리자 페이지에 사용자 검색 기능 추가해줘"

## Risk Triggers

The following should bias toward clarification or `WorkSpec` generation:

- auth
- payments
- permissions
- data migration
- deployment
- destructive file/system operations
- multiple subsystems or layers
- unclear request wording
- missing acceptance conditions

## Minimal Policy

If uncertain between direct execute and `WorkSpec`, prefer:

- lightweight `WorkSpec` only for truly local 1-file low-risk fixes
- full `WorkSpec` for anything multi-area, high-risk, ambiguous, or confirmation-dependent

## Anti-Patterns

- always generating a spec
- never generating a spec
- using intuition alone without explicit thresholds
- letting agent confidence override ambiguity
