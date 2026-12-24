---
type: Harness Rule
title: Data Migration Safety
description: Schema and data migrations must preserve user data through additive design, rollback planning, and explicit approval for destructive operations
tags: [harness-rules, data, migrations, safety]
status: stable
generated:
  by: agent/devin
  at: 2026-12-24T07:03:28Z
sources:
  - id: adobe-repository-harness-control-layers
    resource: https://opensource.adobe.com/ai-repo-harness-guide/03-Five-Control-Layers/
    title: Five Control Layers — production database boundaries
---

# Data Migration Safety

Schema and data changes can destroy user data even when the code is correct. Treat migrations as production operations, not as ordinary refactors.

## Before changing schema or data

1. Identify the affected records, relationships, attachments, indexes, and downstream consumers.
2. Decide whether the change is additive, backward-compatible, backward-incompatible, or destructive.
3. Define the deploy ordering between code and migration.
4. Define validation queries or smoke checks for before and after the migration.
5. Define backup, restore, or rollback expectations appropriate to the environment.

## Prefer safe migration shapes

- Prefer additive, backward-compatible changes over rewrites.
- Use expand/contract for incompatible changes: add the new shape, migrate or dual-write, verify, then remove the old shape in a later change.
- Preserve existing identifiers, foreign references, files, and user-created content unless the change explicitly requires otherwise.
- Make migrations idempotent where practical and safe to retry after partial failure.
- Keep seed/reset scripts out of shared or production data paths unless they are explicitly designed for that environment.

## Destructive or production data operations

Never perform destructive or irreversible operations on production or shared user data without explicit approval. This includes dropping tables or columns, deleting rows or files, resetting databases, overwriting user content, or rewriting large datasets.

Before such an operation, state the exact operation, affected scope, backup/restore path, rollback or recovery plan, and verification steps. Approval must be specific to that operation; a general instruction to “fix the migration” is not approval for data destruction.

## Verification

Verify migrations against realistic data shape, not only empty development fixtures. After the migration, confirm the application still reads old and new records, required fields are populated, attachments and links survive, and rollback or recovery remains possible where promised.

## Boundary

Concrete migration frameworks, database names, backup commands, and project-specific runbooks belong in consumer repositories. This rule defines the portable safety invariant.
