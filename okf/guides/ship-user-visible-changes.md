---
type: Playbook
title: Ship User-Visible Changes
description: Changelog, handbook, and version discipline when users see the change
tags: [playbook, release, documentation]
status: stable
generated:
  by: agent/cursor
  at: 2026-11-28T21:00:00Z
---

# Ship User-Visible Changes

When a change affects what **end users** see or do, ship documentation and version signals with the code.

## Do

- Update user handbook, in-app help, or release notes when UX or workflows change
- Note user-facing items in changelog or PR description when the product maintains one
- Use the repo’s SemVer or release policy for visible features and fixes
- Separate ops-only changes (`Changelog: none`) from user-facing work

## Optional ship automation

Some repos allow commit-push-merge when a feature is explicitly done — that policy is **project-local**, not a harness default. Follow user instruction and project rules first.

## Boundary

Deploy targets (VPS, app store, PB host), changelog file paths, and merge-without-ask policies belong in project rules.