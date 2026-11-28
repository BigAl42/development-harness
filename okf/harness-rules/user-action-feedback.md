---
type: Harness Rule
title: User Action Feedback
description: Every primary user action shows visible success or failure — no silent no-ops
tags: [harness-rules, ui, ux]
status: stable
generated:
  by: agent/cursor
  at: 2026-11-28T20:55:00Z
sources:
  - id: trading-engine-pwa-feedback
    resource: /trading-engine/.cursor/rules/pwa-user-feedback.mdc
    title: PWA user feedback (generalized)
---

# User Action Feedback

Users lose trust when controls appear to do nothing. Async work and success paths must be visible.

## Do

- Every primary action shows in-place status near the control: pending → success **or** a concrete failure reason
- Async helpers return structured results (e.g. success + message / failure + reason), not bare booleans alone
- Prefer local status near the button; global banners alone are easy to miss when scrolled
- Dirty forms that need explicit save show a short unsaved hint
- Distinguish permission prompts (e.g. notifications) from preference toggles
- Queued or background work shows pending copy on the **originating** screen until a durable outcome exists

## Do not

- Clear errors on success with no positive feedback
- Await long-running browser APIs without timeout and user-visible failure
- Disable the only feedback channel while busy without a pending label on the control
- Treat queue acknowledgment as success when the user still cannot see the final outcome

## Validation errors

Surface field-level and API validation messages in the UI — not only in the console or SDK default text.

## Boundary

Copy locale, shared error helpers, and component libraries belong in project rules.