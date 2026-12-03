---
type: Harness Rule
title: View Navigation and Drilldowns
description: Read-only vs mutation views, domain-layer aggregation, explicit drilldown navigation
tags: [harness-rules, ui, navigation, architecture]
status: stable
generated:
  by: agent/cursor
  at: 2026-11-28T20:55:00Z
sources:
  - id: kassensystem-view-architektur
    resource: /kassensystem/.cursor/rules/view-architektur-und-drilldowns.mdc
    title: View architecture and drilldowns (generalized)
---

# View Navigation and Drilldowns

For interactive apps with multiple screens, list/detail flows, and role-based read-only modes.

## Read-only vs mutation

Views marked read-only or replica/slave must not perform create/update/delete or import master data. Mutations stay in explicit admin or primary views.

## Aggregation in the domain layer

Totals, statistics, and rollups are computed once in the domain or server layer and exposed to the UI. Do not duplicate the same aggregation logic in the client.

## Explicit drilldown actions

List rows are not entirely clickable for detail navigation by default. Open drilldowns via visible controls (detail button, icon, menu item) so row tap does not conflict with other actions.

## Drilldown as its own view

Render detail/drilldown as a dedicated view in global navigation state or a separate window — not as a nested overlay under the list. Keep global chrome (status bars, headers) free of drilldown-only content.

## Wire new views completely

When adding or renaming views, ensure routing/navigation includes imports, route cases, and required callbacks (`onBack`, `onClose`, etc.). After refactors, run a quick build or smoke navigation to catch blank screens.

## Contextual back navigation

Every drilldown offers a visible back control that returns to the prior **business** context, not always the app home, when that context exists.

## Operations and settings IA

For operator-facing areas (queues, workers, health, config that changes while watching live state):

- Give a **first-class navigation destination** when users check status repeatedly, tune settings while viewing that state, and burying the flow under unrelated config forces excessive scrolling.
- **Overview-first layout:** summary counts or status strip first, inline controls on the same scroll surface, detail lists below — not manual-style walls of text.
- Do **not** use page-covering dialogs for routine tuning (pool size, filters); use inline editors on the overview tab.
- Focused create/edit may still use overlays (see `list-catalog-ux` and form overlay guides); destructive actions use explicit confirm patterns (`interactive-crud-completeness`).

## Boundary

View-state variable names, framework routers, currency formatting, and role names (e.g. master/slave) belong in project rules.