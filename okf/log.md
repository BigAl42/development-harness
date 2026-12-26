# Directory Update Log

## 2026-12-26 (v0.14.0)

* **Release v0.14.0**: add [Safety-Critical Hardware Prototypes](/harness-rules/safety-critical-hardware-prototypes.md), [Agentic CAD and Print Validation](/harness-rules/agentic-cad-print-validation.md), and skills `reviewing-mains-hardware-prototype` and `validating-parametric-print-parts`, derived from the 230 V printed-enclosure prototype workflow.

## 2026-12-24 (v0.13.0)

* **Release v0.13.0**: add [Hard Invariants](/harness-rules/hard-invariants.md) with skill `authoring-invariants`, skill `planning-and-specifying-changes`, [Data Migration Safety](/harness-rules/data-migration-safety.md), and [Loop and Cost Budgets](/harness-rules/loop-and-cost-budgets.md); sharpen `grinding-until-pass` with earlier stall detection.

## 2026-12-23 (v0.12.1)

* **Release v0.12.1**: make `evaluating-harness-behavior` consumer-aware by documenting the materialized `apm_modules` evaluator path, separating producer scenario authoring from consumer trace replay, and shipping the eval trace schema as a portable skill reference.

## 2026-12-23 (v0.12.0)

* **Release v0.12.0**: add [Harness Evaluation](/concepts/harness-evaluation.md), playbook [Evaluating Harness Behavior](/guides/evaluating-harness-behavior.md), skill `evaluating-harness-behavior`, context budgets, seven live-agent scenario definitions, enforcement classification, and normalized trace evaluation.

## 2026-12-23 (v0.11.0)

* **Release v0.11.0**: deploy [Agent Principles](/harness-rules/agent-principles.md) as an always-on APM instruction; portable skill `references/` deployment; non-portable source links removed from instruction bodies; strict producer OKF/APM validator; automated floating `latest` tag; cleaner producer lockfile policy.

## 2026-12-07 (v0.10.0)

* **Release v0.10.0**: [Secrets and Crypto Hygiene](/harness-rules/secrets-and-crypto-hygiene.md); guides [Post-Quantum Readiness](/guides/post-quantum-readiness.md), [Crypto Inventory Template](/guides/crypto-inventory-template.md); `auditing-security` PQC checklist; Harness2 track [post-quantum crypto roadmap](../docs/harness-proposals/harness2-proposal-post-quantum-crypto-roadmap.md).

## 2026-12-04 (v0.9.1)

* **Release v0.9.1**: Sharpen [Mobile Web Shell](/harness-rules/mobile-web-shell.md) (forms, tabs, locale decimals); dedupe guidance in skills `authoring-project-rules`, `integrating-development-harness`

## 2026-12-03 (v0.9.0)

* **Release v0.9.0**: Agent engineering skill bundle (13 skills + `suggesting-skills`); playbook [Agent Engineering Skills](/guides/agent-engineering-skills.md)

## 2026-12-03 (v0.8.1)

* **Release v0.8.1**: Harness rule [List and Catalog UX](/harness-rules/list-catalog-ux.md); guide [Form Overlays on Lists](/guides/form-overlays-on-lists.md); skill `building-skills-from-patterns`; sharpen [View Navigation and Drilldowns](/harness-rules/view-navigation-and-drilldowns.md) (ops IA)

## 2026-12-03 (v0.8.0)

* **Release v0.8.0**: OKF operational skills — `capturing-okf-baseline`, `updating-okf-knowledge`, `validating-okf-bundle`, `maintaining-living-project-summary`; guide [OKF Bundle Operations](/guides/okf-bundle-operations.md); sharpen [OKF Knowledge Workflow](/harness-rules/okf-knowledge-workflow.md) with skill index

## 2026-12-03

* **Release v0.7.3**: Document mandatory Git tag `vX.Y.Z` on producer release (README, harness-deployment, OKF playbook, harness-rules skill, Harness2)
* **Release v0.7.2**: Devin Desktop via APM `windsurf`; [Consumer Harness Policy](/guides/consumer-harness-policy.md); reference [Harness targets and .agents layout](/concepts/agents-directory-layout.md); `.agents/skills` for project skills; integrating skill + consumer integration templates updated

## 2026-11-28

* **Release v0.7.1**: Harness2 loop — concept, playbook, skill `harness2-improvement-proposal`; guide `consumer-cursor-policy` (deploy strategies A/B)
* **Release v0.7.0**: UI pattern rules (view navigation, CRUD, feedback, integration path, CLI). Guides: authoring-project-rules, living-project-summary, ship-user-visible-changes. Tier model; sharpened quality-gates, agent-principles, mobile-web-shell, domain-logic-first.

## 2026-08-16

* **Update**: Floating git tag `latest` points at newest release; document pin vs latest
* **Creation**: DESIGN.md harness rule, playbook, and skill `authoring-design-md` (v0.6.0) — Google Labs design.md format for consumer UI identity
* **Update**: Consumer integration playbook/skill mention DESIGN.md; pin docs to v0.6.0
* **Creation**: Consumer integration playbook + skill `integrating-development-harness` (v0.5.0)
* **Update**: APM instruction mirror, index, README, mapping

## 2026-08-12

* **Update**: Genericize situational rules (v0.4.2) — drop project nouns (`household`, `whats-new`, app-specific nav paths) from rule text and `applyTo`
* **Update**: P0 APM alignment (v0.4.1) — narrow `applyTo` on situational instructions; pin `targets:` in `apm.yml`; document `apm compile --validate`; CI workflow
* **Creation**: Harness rules extracted from energy-tracker + kredit-tracker (v0.4.0)
  - `okf-knowledge-workflow` — consume/maintain OKF in consumer repos
  - `domain-logic-first` — pure calc, metrics before UI, parallel module isolation
  - `sharing-privacy` — membership ACL, invite-only, no global user directory
  - `web-push-privacy` — no broadcast, preference gates, endpoint hygiene, no VAPID in git
  - `mobile-web-shell` — portals for fixed overlays, safe areas, touch/input defaults
* **Update**: APM instructions, index, README, deployment/mapping tables

## 2026-08-11

* **Update**: English-only harness rule; full bundle translated to English (v0.3.0)
* **Update**: Harness rules model — rules in `okf/harness-rules/`; `.cursor/rules/` generated only (gitignored)
* **Update**: OKF v0.2 conformance and meta playbook
* **Creation**: Initial bundle (extracted from Cursor user rules and event-pos-desktop)
