# Harness2 proposal: Post-quantum crypto roadmap (workspace program)

- **Consumer repo:** workspace-wide (infra + APM consumers)
- **Task summary:** Implement phased PQC readiness: inventories, harness guides/rule, Traefik baseline, app rotation docs, pilot plan.
- **Evidence:** Workspace crypto scan; [hetzner deploy/traefik-n1](https://github.com/BigAl42/hetzner-cloud-agent-dev); kassensystem `tls.rs` RSA-2048.

## Findings implemented in harness

| Item | Outcome |
|------|---------|
| PQC playbook | `okf/guides/post-quantum-readiness.md` |
| Inventory template | `okf/guides/crypto-inventory-template.md` |
| Harness rule | `secrets-and-crypto-hygiene` |
| auditing-security skill | PQC checklist section |

## Consumer boundaries

Per-repo `okf/security/*` and deploy changes stay in each repository.

## Checklist

- [x] Stack-neutral normative bullets
- [x] APM mapping for new rule
- [ ] Consumer pin v0.10+ after release