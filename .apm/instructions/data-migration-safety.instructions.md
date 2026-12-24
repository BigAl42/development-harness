---
applyTo: "**/migrations/**,**/migration*,**/schema*,**/db/**,**/database/**,**/seed*,**/backup*,**/restore*"
description: "Harness Rule: Preserve user data; destructive production operations require explicit approval and recovery planning"
harnessRule: data-migration-safety
source: okf/harness-rules/data-migration-safety.md
---

# Harness Rule: Data Migration Safety

Prefer additive, backward-compatible migrations and expand/contract deploy ordering. Never drop, delete, reset, or rewrite production/shared user data without explicit operation-specific approval, backup or recovery planning, and post-migration verification.
