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

## Boundary

View-state variable names, framework routers, currency formatting, and role names (e.g. master/slave) belong in project rules.