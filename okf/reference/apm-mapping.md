---
type: Reference
title: OKF → APM Mapping
description: Mapping from OKF harness rules to APM instructions (not to Cursor rules)
tags: [apm, reference, harness-rules]
status: stable
generated:
  by: agent/devin
  at: 2026-12-23T12:00:00Z
---

# OKF → APM Mapping

Harness rules live in `okf/harness-rules/`. APM instructions are the deployable derivation. Harness targets (`.cursor/rules/` etc.) are generated — see [Harness Deployment](/reference/harness-deployment.md).

| Harness Rule (OKF) | APM Instruction | harnessRule | applyTo |
|--------------------|-----------------|-------------|---------|
| `harness-rules/english-language.md` | `english-language.instructions.md` | english-language | `**` |
| `harness-rules/instruction-following.md` | `instruction-following.instructions.md` | instruction-following | `**` |
| `harness-rules/communication.md` | `communication.instructions.md` | communication | `**` |
| `harness-rules/coding-principles.md` | `coding-principles.instructions.md` | coding-principles | `**` |
| `harness-rules/context-reasoning.md` | `context-reasoning.instructions.md` | context-reasoning | `**` |
| `harness-rules/quality-gates.md` | `quality-gates.instructions.md` | quality-gates | `**` |
| `harness-rules/hard-invariants.md` | `hard-invariants.instructions.md` | hard-invariants | rules, invariants, workflows, hooks |
| `harness-rules/data-migration-safety.md` | `data-migration-safety.instructions.md` | data-migration-safety | `**` |
| `harness-rules/loop-and-cost-budgets.md` | `loop-and-cost-budgets.instructions.md` | loop-and-cost-budgets | `**` |
| `harness-rules/okf-knowledge-workflow.md` | `okf-knowledge-workflow.instructions.md` | okf-knowledge-workflow | `okf/**` |
| `harness-rules/domain-logic-first.md` | `domain-logic-first.instructions.md` | domain-logic-first | lib + test scripts |
| `harness-rules/sharing-privacy.md` | `sharing-privacy.instructions.md` | sharing-privacy | acl / invite / membership |
| `harness-rules/web-push-privacy.md` | `web-push-privacy.instructions.md` | web-push-privacy | push / SW / notifications |
| `harness-rules/mobile-web-shell.md` | `mobile-web-shell.instructions.md` | mobile-web-shell | tsx/jsx/css / shell / nav |
| `harness-rules/design-md.md` | `design-md.instructions.md` | design-md | DESIGN.md + UI/CSS |
| `harness-rules/view-navigation-and-drilldowns.md` | `view-navigation-and-drilldowns.instructions.md` | view-navigation-and-drilldowns | UI routes/views |
| `harness-rules/list-catalog-ux.md` | `list-catalog-ux.instructions.md` | list-catalog-ux | list/catalog pages |
| `harness-rules/interactive-crud-completeness.md` | `interactive-crud-completeness.instructions.md` | interactive-crud-completeness | UI components |
| `harness-rules/user-action-feedback.md` | `user-action-feedback.instructions.md` | user-action-feedback | UI components |
| `harness-rules/integration-path-verification.md` | `integration-path-verification.instructions.md` | integration-path-verification | `**` |
| `harness-rules/cli-agent-friendly.md` | `cli-agent-friendly.instructions.md` | cli-agent-friendly | CLI paths |
| `harness-rules/secrets-and-crypto-hygiene.md` | `secrets-and-crypto-hygiene.instructions.md` | secrets-and-crypto-hygiene | env, deploy, okf/security |
| `harness-rules/safety-critical-hardware-prototypes.md` | `safety-critical-hardware-prototypes.instructions.md` | safety-critical-hardware-prototypes | hardware, schematic, wiring, PCB/KiCad, enclosure |
| `harness-rules/agentic-cad-print-validation.md` | `agentic-cad-print-validation.instructions.md` | agentic-cad-print-validation | Sculta/OpenSCAD/FreeCAD, STL/3MF/STEP/OBJ, enclosure/CAD |
| `harness-rules/agent-principles.md` | `agent-principles.instructions.md` | agent-principles | `**` |
| `guides/okf-v0.2-application.md` | `okf-v0.2-application.instructions.md` | okf-v0.2-application | `okf/**`, `.apm/**`, `apm.yml` |
| `guides/consumer-integration.md` | `consumer-integration.instructions.md` | consumer-integration | `apm.yml`, lockfile, AGENTS, local rules |
| `guides/design-md-application.md` | `design-md-application.instructions.md` | design-md-application | DESIGN.md, apm.yml |
| `guides/authoring-project-rules.md` | `authoring-project-rules.instructions.md` | authoring-project-rules | `.cursor/rules`, apm.yml |

### Guides (reference, optional deploy)

| Guide | Path |
|-------|------|
| Living Project Summary | `okf/guides/living-project-summary.md` |
| Form Overlays on Lists | `okf/guides/form-overlays-on-lists.md` |
| OKF Bundle Operations | `okf/guides/okf-bundle-operations.md` |
| Ship User-Visible Changes | `okf/guides/ship-user-visible-changes.md` |
| Consumer Harness Policy | `okf/guides/consumer-harness-policy.md` |
| Evaluating Harness Behavior | `okf/guides/evaluating-harness-behavior.md` |

### Concepts (reference)

| Concept | Path |
|---------|------|
| Harness targets and `.agents` layout | `okf/concepts/agents-directory-layout.md` |
| Harness Evaluation | `okf/concepts/harness-evaluation.md` |

### Skills

| Skill | Path | Role |
|-------|------|------|
| `harness-rules` | `.apm/skills/harness-rules/` | Author/maintain this package |
| `integrating-development-harness` | `.apm/skills/integrating-development-harness/` | Wire this package into a consumer repo |
| `authoring-design-md` | `.apm/skills/authoring-design-md/` | Create/update consumer root DESIGN.md |
| `authoring-project-rules` | `.apm/skills/authoring-project-rules/` | Consumer `.mdc` without harness dupes |
| `authoring-invariants` | `.apm/skills/authoring-invariants/` | Declare and enforce consumer hard invariants |
| `planning-and-specifying-changes` | `.apm/skills/planning-and-specifying-changes/` | Plan/spec non-trivial changes before implementation |
| `harness2-improvement-proposal` | `.apm/skills/harness2-improvement-proposal/` | Draft harness package improvements after tasks |
| `capturing-okf-baseline` | `.apm/skills/capturing-okf-baseline/` | OKF full resync |
| `updating-okf-knowledge` | `.apm/skills/updating-okf-knowledge/` | OKF incremental update |
| `validating-okf-bundle` | `.apm/skills/validating-okf-bundle/` | Run project OKF validator |
| `maintaining-living-project-summary` | `.apm/skills/maintaining-living-project-summary/` | Root architecture overview |
| `building-skills-from-patterns` | `.apm/skills/building-skills-from-patterns/` | Encode repeated workflows |
| `evaluating-harness-behavior` | `.apm/skills/evaluating-harness-behavior/` | Maintain eval scenarios, traces, budgets, enforcement classification |
| `reviewing-mains-hardware-prototype` | `.apm/skills/reviewing-mains-hardware-prototype/` | Pre-build hazardous-energy prototype review |
| `validating-parametric-print-parts` | `.apm/skills/validating-parametric-print-parts/` | Validate parametric CAD and 3D-print exports |
| Agent engineering bundle | `.apm/skills/*` (see guide) | Debug, test, review, ship — [Agent Engineering Skills](/guides/agent-engineering-skills.md) |
| Post-quantum readiness | `okf/guides/post-quantum-readiness.md` | Threat model, hybrid TLS phases |
| Crypto inventory | `okf/guides/crypto-inventory-template.md` | Consumer `okf/security/` |
