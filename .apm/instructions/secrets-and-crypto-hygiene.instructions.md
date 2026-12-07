---
applyTo: "**/.env*,**/secrets/**,**/docker-compose*.yml,**/deploy/**,okf/security/**"
description: "Harness Rule: TLS minimums, no secrets in git, AES-256 at rest, algorithm agility, no custom crypto"
harnessRule: secrets-and-crypto-hygiene
source: okf/harness-rules/secrets-and-crypto-hygiene.md
---

# Harness Rule: Secrets and Crypto Hygiene

TLS 1.2+ on public HTTPS; no secrets in git; strong symmetric at rest; rotate long-lived keys; document crypto in okf/security/; never implement custom PQC/ciphers in app code.

Source: `okf/harness-rules/secrets-and-crypto-hygiene.md`