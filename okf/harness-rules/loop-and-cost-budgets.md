---
type: Harness Rule
title: Loop and Cost Budgets
description: Autonomous retries, watchers, eval matrices, and child-agent fan-out must have explicit success criteria, budgets, and stop conditions
tags: [harness-rules, agent-ops, cost, reliability]
status: stable
generated:
  by: agent/devin
  at: 2026-12-24T07:03:28Z
sources:
  - id: cursor-agent-best-practices
    resource: https://cursor.com/blog/agent-best-practices
    title: Long-running agent loops and hooks
  - id: adobe-repository-harness-control-layers
    resource: https://opensource.adobe.com/ai-repo-harness-guide/03-Five-Control-Layers/
    title: Observability and lifecycle controls
---

# Loop and Cost Budgets

Autonomous work must remain bounded. A loop without a success condition, budget, or stall detector turns a small problem into uncontrolled cost and noise.

## Before starting a loop

Define:

1. **Success condition** — the exact command, artifact, user-visible state, or approval that ends the loop
2. **Budget** — maximum iterations, time, retries, agents, or other relevant cost
3. **Progress signal** — what evidence shows the loop is moving toward success
4. **Stop condition** — repeated failure, no progress, rising risk, missing authority, or a design decision that needs a human
5. **Escalation output** — the evidence and next decision the user needs when the budget ends

## During autonomous work

- Fix one cause at a time; do not broaden scope to make a red check disappear.
- Stop when the same failure repeats without new information or when error counts increase instead of decrease.
- Bound retries for transient infrastructure failures and distinguish them from product regressions.
- Do not create unbounded watchers, polling loops, recursive child sessions, or broad eval matrices by default.
- Ask before fan-out when parallelism consumes meaningful quota or cost; prefer small batches and a clear join condition.

## When the budget ends

Report the budget consumed, current blocker, evidence already gathered, and the smallest next decision. Do not keep grinding silently and do not claim success because the loop merely ran.

## Boundary

Concrete quotas, test commands, hook implementations, and platform-specific budget controls belong in consumer repositories or the host harness configuration. This rule defines the portable operating constraint.
