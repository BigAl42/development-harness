---
type: Playbook
title: Consumer Cursor Policy
description: Deploy strategy A vs B — commit harness targets or install-on-clone
tags: [playbook, consumer, cursor, apm, policy]
status: stable
generated:
  by: agent/cursor
  at: 2026-11-28T22:30:00Z
---

# Consumer Cursor Policy

Pick **one** strategy per repo and document it in the README (one sentence).

## Strategy A — Deploy in repo

**Commit:** `apm.yml`, `apm.lock.yaml`, harness `.cursor/rules/*.mdc`, harness `.agents/skills/*`, plus **your** project rules.

**`.gitignore`:** only `apm_modules/` (do not ignore harness deploy paths).

**After clone:** open in Cursor — no install required.

**Use when:** small team, reproducibility without APM CLI, most tracker/PWA repos.

## Strategy B — Lock only, install on clone

**Commit:** `apm.yml`, `apm.lock.yaml`, **whitelisted** project `.mdc` only (if any).

**`.gitignore`:** harness deploy under `.cursor/rules/` and `.agents/skills/` (except explicit un-ignore for project rules).

**After clone:**

```bash
apm install
apm compile --validate   # optional
```

**Use when:** many local rules already under `.cursor/rules/` with a whitelist (e.g. trading-engine), or minimal git noise.

## Shared rules (both strategies)

| Topic | Rule |
|-------|------|
| Pin | `BigAl42/development-harness#vX.Y.Z` + committed `apm.lock.yaml` |
| Edit harness deploy | never hand-edit — `apm install` after pin bump |
| Harness rules | `.cursor/rules/*.mdc` from package |
| Harness skills | `.agents/skills/<name>/` from package |
| Project skills | **`.cursor/skills/`** (project convention; not APM-deployed) |
| Pairing | harness principle + `quality-gates-<project>.mdc` with commands |

## Harness2 (after large tasks)

After a substantial PR that touched agent config or repeated new guidance:

1. Run skill `harness2-improvement-proposal`
2. Save output under `docs/harness-proposals/` if useful
3. Open harness PR only when a pattern is stack-neutral and repeats

Playbook: [Harness2 Improvement Proposal](/guides/harness2-improvement-proposal.md)

## Related

- [Consumer Integration](/guides/consumer-integration.md)
- Skill `integrating-development-harness`