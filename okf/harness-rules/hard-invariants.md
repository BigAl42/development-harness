---
type: Harness Rule
title: Hard Invariants
description: Separate non-negotiable constraints from guidance and enforce them deterministically where possible
tags: [harness-rules, governance, enforcement]
status: stable
generated:
  by: agent/devin
  at: 2026-12-24T07:03:28Z
sources:
  - id: adobe-repository-harness-control-layers
    resource: https://opensource.adobe.com/ai-repo-harness-guide/03-Five-Control-Layers/
    title: Five Control Layers — INVARIANTS and permission boundaries
  - id: anthropic-deterministic-instructions
    resource: https://code.claude.com/docs/en/best-practices
    title: Deterministic and non-deterministic instructions
---

# Hard Invariants

A hard invariant is a constraint that must hold every time, not a preference the agent may weigh against other goals. Keep the list small and explicit. If almost everything is called invariant, nothing is.

## Identify

Use hard invariants only for constraints with severe blast radius or no legitimate exceptions, such as:

- secrets must never be committed
- generated deployment targets must not be edited as source files
- destructive production data operations must not run without explicit approval
- branch protection and required review must not be bypassed

Do not use them for ordinary style, architecture taste, or context-dependent tradeoffs.

## Declare

Each invariant should state:

1. **Invariant** — what must always or never be true
2. **Scope** — the files, environments, operations, or roles it covers
3. **Enforcement** — the concrete mechanism that prevents or detects violation
4. **Failure response** — whether the agent must stop, ask, roll back, or escalate
5. **Approved exception path** — who can approve an exception and how it is recorded

## Enforce

Classify the enforcement honestly:

- **Guidance** — the model is expected to use judgment; exceptions exist
- **Partially enforceable** — some violations are detectable, but correct behavior still needs judgment
- **Consumer-enforced** — the consumer wires the invariant into tests, CI, hooks, deny rules, sandboxing, or runtime policy

Prose in `AGENTS.md`, rules, or skills is not deterministic enforcement. If a rule must hold every time, prefer a check or hard boundary over another paragraph.

## Exceptions and bypasses

Never silently bypass an invariant. Explicit user approval may authorize a narrow exception, but it does not rewrite the invariant. Record the scope and reason when the operation is sensitive or irreversible.

## Boundary

The portable harness defines the classification pattern. Concrete invariants, commands, hooks, deny rules, and branch protections belong in the consumer repository. Do not put product-specific invariants in this package.
