---
type: Playbook
title: Form Overlays on Lists
description: Portal-based sheets and modals for create/edit on catalog pages
tags: [playbook, ui, forms, lists]
status: stable
generated:
  by: agent/cursor
  at: 2026-12-03T13:30:00Z
sources:
  - id: project-tracker-form-modal
    resource: /project-tracker/.cursor/rules/form-modal-pattern.mdc
    title: Form modal pattern
  - id: project-tracker-modal-sheet-skill
    resource: /project-tracker/.cursor/skills/modal-sheet-pattern/SKILL.md
    title: Modal sheet pattern (project skill)
---

# Form Overlays on Lists

Complements harness rule **`list-catalog-ux`**. Technology-neutral pattern for create/edit on list and catalog pages.

## When to use an overlay

- Anlegen/Bearbeiten would bloat the list scroll area or push rows off-screen.
- The list is the primary surface; the form is episodic.

## Core pattern

1. **One open state** — `null` means closed; non-null carries create vs. edit identity.
2. **Portal to document root** — overlays are not trapped inside transformed ancestors (see `mobile-web-shell`).
3. **Dialog semantics** — `role="dialog"`, labelled title, focusable close control.
4. **Dismiss** — backdrop click, Escape, explicit Cancel; **disable** dismiss while async submit runs.
5. **Form reset** — change `key` when switching create ↔ edit so state does not leak.
6. **Close on success** — after valid submit, close and refresh list data.

## What stays inline

- Live controls that mutate list data without a full form (toggles, steppers).
- Navigation-only interactions and KPI rows.
- Quick-create embedded inside an existing picker fieldset when product design calls for it.

## Pairing with list toolbar

One primary button on the toolbar opens the overlay. Secondary filters stay in collapsible toolbar chrome per `list-catalog-ux`.

## Boundary

Shared portal component names, CSS classes, and sticky submit bars are project choices. Document them in project rules and `DESIGN.md` (Forms & overlays section).