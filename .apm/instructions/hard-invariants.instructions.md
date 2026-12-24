---
applyTo: ".cursor/rules/**,AGENTS.md,**/INVARIANTS.md,**/.github/workflows/**,**/hooks/**,apm.yml"
description: "Harness Rule: Keep non-negotiable constraints few, explicit, and honestly enforced"
harnessRule: hard-invariants
source: okf/harness-rules/hard-invariants.md
---

# Harness Rule: Hard Invariants

Keep hard invariants few and explicit. Declare scope, enforcement, failure response, and exception path. Prose is guidance, not deterministic enforcement; severe no-exception rules need tests, CI, hooks, deny rules, sandboxing, or branch protection in the consumer.
