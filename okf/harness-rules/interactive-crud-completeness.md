---
type: Harness Rule
title: Interactive CRUD Completeness
description: When users can create a record, they must also edit and delete it in the product UI
tags: [harness-rules, ui, crud]
status: stable
generated:
  by: agent/cursor
  at: 2026-11-28T20:55:00Z
sources:
  - id: trading-engine-pwa-crud
    resource: /trading-engine/.cursor/rules/pwa-crud-completeness.mdc
    title: PWA CRUD completeness (generalized)
---

# Interactive CRUD Completeness

Whenever the product lets end users **create** an entity through the UI, they must also **edit** and **delete** it through the same product surface.

## Per entity

| Capability | Expectation |
|------------|-------------|
| Create | Guided form or inline create — not CLI-only for normal users |
| Edit | Same form or inline editor — not raw structured data as the default path |
| Delete | Explicit delete control with warning confirmation before the destructive call |

## Lifecycle vs hard delete

Soft states (pause, archive, reject) may exist **in addition** to hard delete for user-created records — not as a substitute when the user expects removal.

## Exclusions

Engine-owned read-only lists, job results, telemetry, and singleton settings upserts are out of scope unless the product explicitly treats them as user-owned.

## Checklist before shipping create

1. Edit path exists in the UI
2. Delete + confirm warning exists
3. Authorization allows delete for the authenticated owner (when a backend enforces it)
4. User-visible changelog or release notes if the product ships them

## Boundary

Collection names, delete helpers, schema bootstrap, and copy language belong in project rules.