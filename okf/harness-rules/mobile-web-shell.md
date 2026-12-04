---
type: Harness Rule
title: Mobile Web Shell
description: Fixed overlays, safe areas, and touch/input defaults for mobile web and PWAs
tags: [harness-rules, mobile, pwa, ios, ui]
status: stable
generated:
  by: agent/cursor
  at: 2026-08-12T05:45:00Z
sources:
  - id: kredit-tracker-mobile-ios-shell
    resource: /kredit-tracker/.cursor/rules/mobile-ios-shell.mdc
    title: iOS/Mobile Shell (generalized)
  - id: energy-tracker-agents-ios
    resource: /energy-tracker/AGENTS.md
    title: iOS / PWA notes (partial)
  - id: trading-engine-pwa-mobile-forms
    resource: /trading-engine/.cursor/rules/pwa-mobile-forms.mdc
    title: PWA mobile forms and tabs (partial)
---

# Mobile Web Shell

For mobile web apps and Homescreen PWAs (especially iOS Safari).

## Fixed overlays

Render tab bars, sheet menus, and similar **fixed** overlays at the document root — use your framework’s portal/teleport pattern so fixed positioning is not trapped inside transformed or filtered ancestors.

`position: fixed` inside ancestors with `backdrop-blur`, `filter`, or `transform` is positioned relative to that ancestor on iOS — UI state may toggle while the overlay stays invisible.

*Example (React):* `createPortal(..., document.body)` — other stacks use equivalent root portals.

## Safe areas and layout

- Use `viewport-fit=cover` (or framework equivalent) when drawing edge-to-edge chrome
- Apply `env(safe-area-inset-*)` to sticky headers and bottom chrome
- Prefer a bottom tab bar on small screens when the product has primary destinations; keep a denser nav on desktop if needed

## Touch and forms

- Touch targets ≈ 44×44 CSS px
- Form control font-size ≥ 16px to avoid Safari auto-zoom
- Horizontal chip/filter rows should scroll, not wrap awkwardly
- Form fields: full width on narrow viewports, `min-width: 0`, stack vertically when multi-column layouts collapse
- Locale-aware **decimal** parsing in the domain layer — do not use raw `Number()` on localized user input
- Typeaheads and dropdowns: anchor under the field (full width), not floating panels that ignore scroll

## Tabs and scroll (small viewports)

- Avoid **sticky** tab bars that cover scrolling form content on narrow screens
- Horizontal tab scroll is fine; leave vertical gap before the first field
- Respect safe-area insets on chrome already using them

## PWA push testing (iOS)

Homescreen install via Safari; notifications often invisible while the app is foregrounded — document leave/lock for manual tests. Concrete APIs stay in project rules.
