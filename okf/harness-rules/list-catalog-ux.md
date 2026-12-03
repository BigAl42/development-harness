---
type: Harness Rule
title: List and Catalog UX
description: Searchable entity lists with collapsible filters and modal-first create/edit
tags: [harness-rules, ui, lists, forms]
status: stable
generated:
  by: agent/cursor
  at: 2026-12-03T13:30:00Z
sources:
  - id: project-tracker-list-page-ux
    resource: /project-tracker/.cursor/rules/list-page-ux.mdc
    title: List page UX (generalized)
  - id: project-tracker-form-modal
    resource: /project-tracker/.cursor/rules/form-modal-pattern.mdc
    title: Form modal on lists (generalized)
---

# List and Catalog UX

For entity list and catalog screens (tables, cards, searchable inventories).

## Toolbar

- Primary **search** stays visible, with a placeholder that states which fields are searchable.
- **Secondary filters** live in a collapsible region; the summary control shows how many filters are active and optionally the result count.
- **Primary create** is one visible control on the toolbar — not hidden below the fold.

## Rows

- Prefer a dedicated row or card component over large inline markup in the page file.
- Narrow viewports: single column; place primary actions below content with touch-sized targets (see `mobile-web-shell`).
- Status uses consistent visual tokens — read the product `DESIGN.md` or project token rules first.

## Forms on list pages

- **Default:** create and edit open in an **overlay** (sheet or modal) from the toolbar — not a permanent large form above the list scroll area.
- **Exceptions:** full-route forms, inline live controls (toggles, steppers), embedded quick-create inside pickers, pages where the whole route is the form.

Pair overlay behavior with guide [Form Overlays on Lists](/okf/guides/form-overlays-on-lists.md).

## Optional KPI strip

Dense lists may show a compact summary grid above the toolbar when users need at-a-glance counts — keep it small.

## Boundary

Component names, CSS classes, handbook update scripts, search `role`/`enterKeyHint` details, and copy locale belong in project rules.