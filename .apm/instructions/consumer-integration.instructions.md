---
applyTo: "apm.yml,apm.lock.yaml,AGENTS.md,.cursor/rules/**,.gitignore"
description: "Playbook: integrate harness via APM — install, compile AGENTS.md, .agents/skills, optional windsurf (Devin)"
harnessRule: consumer-integration
source: okf/guides/consumer-integration.md
---

# Consumer Integration

Add `BigAl42/development-harness#v0.12.1` under `dependencies.apm`. Default `targets: [cursor]`; add `windsurf` for Devin Desktop. Run `apm install` then `apm compile`. Commit `apm.yml` + lockfile. Project skills under `.agents/skills/`. Dedupe local rules; keep stack/domain/commands. Use skill `integrating-development-harness` for the full playbook and policy.
