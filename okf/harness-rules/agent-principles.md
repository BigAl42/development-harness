---
type: Harness Rule
title: Agent Principles
description: Real environment, autonomy, minimal scope — foundation of all harness rules
tags: [harness-rules, principles, agent]
status: stable
generated:
  by: agent/cursor-cloud
  at: 2026-08-11T08:09:00Z
sources:
  - id: musicmaker-agent-workflow
    resource: /musicmaker/.cursor/rules/agent-workflow.mdc
    title: verification loop (partial)
---

# Agent Principles

## Real environment

Use shell access and network. Run commands yourself. Diagnose and retry after failure.

## Autonomy

Derive intent from the full conversation. Keep scope minimal. Read project conventions before writing code.

## Verify before done

State what “done” means (behavior, tests, manual checks). Run or describe verification that proves it. If verification fails, fix and re-check or report a concrete blocker — do not assume success.

## Related rules

- [Instruction Following](/harness-rules/instruction-following.md)
- [Coding Principles](/harness-rules/coding-principles.md)
- [Context Reasoning](/harness-rules/context-reasoning.md)
- [English Language](/harness-rules/english-language.md)
