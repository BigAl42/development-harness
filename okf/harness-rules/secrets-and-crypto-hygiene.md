---
type: Harness Rule
title: Secrets and Crypto Hygiene
description: Transport minimums, no secrets in git, symmetric strength, algorithm agility, rotation
tags: [harness-rules, security, cryptography, secrets]
status: stable
generated:
  by: agent/cursor
  at: 2026-12-07T09:00:00Z
sources:
  - id: pqc-roadmap-workspace
    resource: /development-harness/docs/harness-proposals/harness2-proposal-post-quantum-crypto-roadmap.md
    title: Post-quantum crypto roadmap (workspace)
---

# Secrets and Crypto Hygiene

Applies to services that handle user data, credentials, or deploy to the public internet.

## Transport

- Public HTTPS: **TLS 1.2 minimum**; prefer **TLS 1.3**.  
- Do not disable certificate verification in production clients.  
- Pinning (fingerprints) is for **known peers** only — document rotation when pins change.

## Secrets

- Never commit private keys, VAPID secrets, database URLs with passwords, or `.env` with live values.  
- Use `.env.example` with empty placeholders only.  
- Rotate credentials after exposure or on a documented schedule for long-lived keys.

## Symmetric and hashing

- Data at rest: **AES-256** or platform default of equivalent strength.  
- Passwords: use the framework’s password hasher — do not invent schemes.  
- Invites/tokens: HMAC or signed tokens with server secret from env — not hardcoded.

## Algorithm agility

- Keys and certs must be replaceable without code changes (env paths, volume mounts).  
- Prefer shorter certificate TTL where operational cost allows.  
- Track post-quantum migration in `okf/security/crypto-inventory.md` — playbook [Post-quantum readiness](/okf/guides/post-quantum-readiness.md).

## Custom cryptography

- **Do not** implement novel ciphers, KEM, or signature schemes in app code.  
- Use OS/TLS library and maintained dependencies.

## Boundary

Host-specific Traefik labels, ACME email, bucket names, and rotation runbooks belong in project OKF or deploy docs.