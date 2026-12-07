---
type: Playbook
title: Crypto Inventory Template
description: Columns and workflow for per-repo cryptography and secrets inventory
tags: [playbook, security, okf]
status: stable
generated:
  by: agent/cursor
  at: 2026-12-07T09:00:00Z
---

# Crypto Inventory Template

Copy into each consumer: `okf/security/crypto-inventory.md` (English). Link from domain `okf/security/index.md`.

## Table columns

| Column | Example values |
|--------|----------------|
| **Asset** | Public web app, PocketBase API, Web Push, P2P sync |
| **Exposure** | `public` / `tailscale` / `lan` / `p2p` |
| **TLS termination** | Traefik ACME, app-native, none |
| **Crypto in use** | TLS 1.3, RSA-2048 cert, ECDSA VAPID, HMAC-SHA256 invites |
| **Secrets location** | `.env`, `./secrets/`, host vault — never git |
| **Data class** | A–F per [Post-quantum readiness](post-quantum-readiness.md) matrix |
| **Retention** | How long ciphertext must stay confidential |
| **Owner** | Human or team |
| **Rotation** | Manual steps + cadence (e.g. VAPID yearly) |
| **PQC notes** | Hybrid TLS pilot Y/N; blocked on vendor |

## Workflow

1. Fill inventory when adding a new external surface or backup target.  
2. Update in the same PR as deploy/auth changes.  
3. Append `okf/log.md` for structural security changes.  
4. **Annual review** — date next review in `okf/security/operations-review.md`.

## Master roll-up

Infra repo (e.g. hetzner-cloud-agent-dev) maintains a **master** table linking each consumer inventory path — no duplicate secret values in OKF.