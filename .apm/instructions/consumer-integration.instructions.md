---
applyTo: "apm.yml,apm.lock.yaml,AGENTS.md,.cursor/rules/**,.gitignore"
description: "Playbook: integrate harness via APM — install, compile AGENTS.md, .agents/skills, optional windsurf (Devin)"
harnessRule: consumer-integration
source: okf/guides/consumer-integration.md
---

# Consumer Integration

Add `BigAl42/development-harness#v0.10.0` under `dependencies.apm`. Default `targets: [cursor]`; add `windsurf` for Devin Desktop. Run `apm install` then `apm compile`. Commit `apm.yml` + lockfile. Project skills under `.agents/skills/`. Dedupe local rules; keep stack/domain/commands. Policy: `okf/guides/consumer-harness-policy.md`. Skill `integrating-development-harness`.

Source: `okf/guides/consumer-integration.md`
