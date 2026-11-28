---
type: Harness Rule
title: Quality Gates Before Commit
description: Tests and builds must pass before commit — template for consumer projects
tags: [harness-rules, testing, ci, commit]
status: stable
generated:
  by: agent/cursor-cloud
  at: 2026-08-11T08:09:00Z
sources:
  - id: event-pos-tests-vor-commit
    resource: /event-pos-desktop/.cursor/rules/tests-vor-commit.mdc
    title: tests-vor-commit (generalized)
  - id: kassensystem-tests-vor-commit
    resource: /kassensystem/.cursor/rules/tests-vor-commit.mdc
    title: tests, frontend build, and release build before commit
---

# Quality Gates Before Commit

Generalized harness rule from event-pos-desktop. **Concrete commands** belong in project rules of the target repo.

## Commit-ready definition

Do not commit while tests are failing or skipped to force a green tree. “Commit-ready” means the project's required checks passed — not merely that the agent stopped editing.

## Tests

All relevant tests must pass before commit. Use the project's test command.

## Build

Verify production or release build when changes affect the build, dependencies, or native/runtime packaging. Heavy release builds may run manually or in CI when hooks intentionally skip them for runtime — document that in the project rule.

## Hooks

Respect pre-commit hooks. In CI, hooks may be disabled when the pipeline runs the same checks.

## New or changed behavior

Features touched by the change should stay covered by existing tests or gain meaningful tests; do not weaken gates to land unrelated work.

## Boundary

This harness rule defines the **principle**. Project rules (e.g. `npm run test:all`, `npx tauri build`) implement it concretely.
