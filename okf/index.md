---
okf_version: "0.2"
---

# BigAl42 Development Harness

Portable **Harness Rules** as an OKF v0.2 bundle. APM derives instructions and deploys to harness targets (Cursor, Copilot, …).

# Concepts

* [Harness Rules — Model](concepts/harness-rules-model.md) - Harness rules vs. project rules vs. deploy targets
* [Harness targets and .agents layout](concepts/agents-directory-layout.md) - AGENTS.md, `.agents/skills`, Devin (`windsurf`)
* [Harness2 — Improvement Loop](concepts/harness2-improvement-loop.md) - Feedback from consumer work into the package
* [Harness Evaluation](concepts/harness-evaluation.md) - Behavioral evals, context budgets, and enforcement classification

# Harness Rules

* [Agent Principles](harness-rules/agent-principles.md) - Foundation of all harness rules
* [English Language](harness-rules/english-language.md) - All text and documentation in English
* [Instruction Following](harness-rules/instruction-following.md) - Follow all instructions completely
* [Communication](harness-rules/communication.md) - Code citations, prose, links
* [Coding Principles](harness-rules/coding-principles.md) - Scope, conventions, tests
* [Context Reasoning](harness-rules/context-reasoning.md) - Intent from conversation history
* [Quality Gates](harness-rules/quality-gates.md) - Tests/build before commit (template)
* [Hard Invariants](harness-rules/hard-invariants.md) - Non-negotiables with honest enforcement
* [Data Migration Safety](harness-rules/data-migration-safety.md) - Additive migrations, rollback, approval for destructive operations
* [Loop and Cost Budgets](harness-rules/loop-and-cost-budgets.md) - Bounded retries, watchers, and agent fan-out
* [OKF Knowledge Workflow](harness-rules/okf-knowledge-workflow.md) - Consume/maintain `okf/` in consumer repos
* [Domain Logic First](harness-rules/domain-logic-first.md) - Pure calc, metrics before UI, module isolation
* [Sharing Privacy](harness-rules/sharing-privacy.md) - Membership-scoped share, invite-only
* [Web Push Privacy](harness-rules/web-push-privacy.md) - No broadcast push; secrets hygiene
* [Mobile Web Shell](harness-rules/mobile-web-shell.md) - Portals, safe areas, touch/input defaults
* [DESIGN.md Visual Identity](harness-rules/design-md.md) - Google Labs DESIGN.md for UI work
* [View Navigation and Drilldowns](harness-rules/view-navigation-and-drilldowns.md) - Read-only views, drilldown UX
* [List and Catalog UX](harness-rules/list-catalog-ux.md) - Search, filters, modal-first forms on lists
* [Interactive CRUD Completeness](harness-rules/interactive-crud-completeness.md) - Create implies edit and delete
* [User Action Feedback](harness-rules/user-action-feedback.md) - No silent UI actions
* [Integration Path Verification](harness-rules/integration-path-verification.md) - E2E product path before ship
* [CLI Agent Friendly](harness-rules/cli-agent-friendly.md) - JSON, exit codes, idempotency
* [Secrets and Crypto Hygiene](harness-rules/secrets-and-crypto-hygiene.md) - TLS, secrets, rotation, PQC agility
* [Safety-Critical Hardware Prototypes](harness-rules/safety-critical-hardware-prototypes.md) - Hazardous-energy separation, protection topology, strain relief, expert review
* [Agentic CAD and Print Validation](harness-rules/agentic-cad-print-validation.md) - Parametric sources, watertight geometry, clearances, print orientation

# Guides

* [Applying OKF v0.2](guides/okf-v0.2-application.md) - OKF spec + harness rules workflow
* [Consumer Integration](guides/consumer-integration.md) - Add this package to a consumer repo via APM
* [Consumer Harness Policy](guides/consumer-harness-policy.md) - Deploy A/B, Devin, `.agents/skills`
* [Applying DESIGN.md](guides/design-md-application.md) - Create/maintain consumer DESIGN.md
* [Authoring Project Rules](guides/authoring-project-rules.md) - Local rules without harness dupes
* [Living Project Summary](guides/living-project-summary.md) - Short root architecture overview
* [OKF Bundle Operations](guides/okf-bundle-operations.md) - Baseline, update, and validate skills
* [Form Overlays on Lists](guides/form-overlays-on-lists.md) - Sheets and modals for catalog create/edit
* [Agent Engineering Skills](guides/agent-engineering-skills.md) - Debug, test, review, and ship skills
* [Post-Quantum Readiness](guides/post-quantum-readiness.md) - Threat model and phased PQC migration
* [Crypto Inventory Template](guides/crypto-inventory-template.md) - Per-repo security inventory
* [Ship User-Visible Changes](guides/ship-user-visible-changes.md) - Changelog and handbook discipline
* [Harness2 Improvement Proposal](guides/harness2-improvement-proposal.md) - Propose harness changes after coding tasks
* [Evaluating Harness Behavior](guides/evaluating-harness-behavior.md) - Maintain scenarios, evaluate traces, triage failures

# Reference

* [Harness Deployment](reference/harness-deployment.md) - OKF → APM → targets
* [OKF → APM Mapping](reference/apm-mapping.md) - File mapping