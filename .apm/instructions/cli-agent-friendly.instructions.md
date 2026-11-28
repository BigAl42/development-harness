---
applyTo: "**/cli/**,**/bin/**,**/*cli*.{py,rs,go,js,ts},**/commands/**"
description: "Harness Rule: CLIs for agents — JSON stdout, exit codes, idempotent mutators"
harnessRule: cli-agent-friendly
source: okf/harness-rules/cli-agent-friendly.md
---

# Harness Rule: CLI Agent Friendly

Commands support structured JSON on stdout, stderr for progress, documented exit codes, idempotent state changes where possible. `--help` documents JSON and error codes.

Source: `okf/harness-rules/cli-agent-friendly.md`