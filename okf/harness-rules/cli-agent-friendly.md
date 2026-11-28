---
type: Harness Rule
title: CLI Agent Friendly
description: CLIs used by agents must emit structured output, meaningful exit codes, and idempotent mutators
tags: [harness-rules, cli, agents]
status: stable
generated:
  by: agent/cursor
  at: 2026-11-28T20:55:00Z
sources:
  - id: musicmaker-cli-creator
    resource: /musicmaker/.cursor/rules/cli-creator.mdc
    title: CLI for agents (generalized)
---

# CLI Agent Friendly

When humans and agents share shell access, CLIs should be deterministic, parseable, and composable. Prefer a well-designed CLI over an MCP wrapper when shell access is available.

## Structured output

- Support `--json` or equivalent on commands that agents call
- JSON on **stdout**; progress, warnings, and spinners on **stderr**
- Prefer flat, consistent types (e.g. timestamps as ISO 8601)
- Streaming: JSON Lines when needed

## Exit codes

- Never return 0 on failure
- Document codes in `--help` (e.g. 0 success, 1 failure, 2 usage, 3 not found, 4 permission, 5 conflict)
- Pair non-zero exits with structured error objects when using JSON

## Idempotency

- Destructive or state-changing commands should be safe to retry
- Prefer `ensure` / `apply` / `sync` over blind create/delete
- When not idempotent, return a distinct exit code so agents can branch

## Self-documenting

- `--help` is the source of truth; show required vs optional args and JSON flag
- Hierarchical help for noun/verb CLIs when applicable

## Boundary

Language runtime, package layout, and concrete command names belong in project rules.