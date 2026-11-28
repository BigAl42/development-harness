---
type: Harness Rule
title: Integration Path Verification
description: User-facing features are done only after the full product path is verified — not when a handler returns OK
tags: [harness-rules, testing, integration]
status: stable
generated:
  by: agent/cursor
  at: 2026-11-28T20:55:00Z
sources:
  - id: trading-engine-feature-e2e
    resource: /trading-engine/.cursor/rules/feature-e2e-testing.mdc
    title: Feature E2E (generalized)
---

# Integration Path Verification

Shipping a feature is not done when a unit test passes or a backend handler returns success. Finish when the **user can see and use the outcome** on a realistic path through the product.

## Full path

For work that crosses UI, persistence, sync, jobs, or workers, exercise the chain end to end — for example:

```
user action
  → durable request or command
  → background processing (if any)
  → writeback to the store the UI reads
  → UI shows the result after refresh or remount
```

Skip a hop in verification only when that hop truly does not exist for the feature — assume it will fail in production otherwise.

## Before calling it done

1. **User-visible success** — The originating screen still shows the outcome after processing finishes
2. **Survive refresh** — Reload or remount still shows the result from durable storage
3. **Filters and empty states** — Defaults do not hide the new data; add reset or CTA when filters can hide it
4. **Required fields** — Create/sync paths do not silently drop records the UI needs
5. **Queue UX** — Queued/running/failed states do not look like a no-op
6. **Automated coverage** — Unit tests for logic plus manual or scripted path through the UI when user-facing
7. **Evidence** — For major user-facing flows, brief walkthrough evidence when practical

## Do not

- Stop at handler OK or job status succeeded alone
- Treat a disappearing transient indicator as done when the durable list is still empty
- Ship without verifying the round-trip the UI depends on

## Boundary

Specific sync daemons, collection names, and ops runbooks belong in project rules and skills.