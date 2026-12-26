# development-harness

Portable **Harness Rules** as an OKF v0.2 bundle + Microsoft APM package. Rules apply across all agent harnesses — they are **not** Cursor rules; they are **derived** into Cursor, Copilot, Claude Code, and others.

## Three layers

```
okf/harness-rules/     ← definition (Harness Rule, harness-agnostic)
       ↓
.apm/instructions/     ← APM deploy primitives
       ↓
.cursor/rules/ etc.     ← generated targets (not source of truth)
```

| Layer | What | Commit? |
|-------|------|---------|
| Harness rules | `okf/harness-rules/*.md` | yes |
| APM | `.apm/instructions/`, `.apm/skills/` | yes |
| Evaluation | `evals/`, `scripts/evaluate-harness.py` | yes |
| Targets | `.cursor/rules/`, `.agents/skills/`, `AGENTS.md` | no (generated) |

Details: [okf/concepts/harness-rules-model.md](okf/concepts/harness-rules-model.md)

## Tiers (technology-agnostic)

| Tier | Examples |
|------|----------|
| 1 Agent meta | English, instruction following, communication, context, agent principles |
| 2 Engineering | Coding principles, quality gates, hard invariants, data migration safety, loop/cost budgets, domain logic first, integration path, CLI agent friendly, secrets/crypto, hardware safety, CAD print validation |
| 3 Cross-product | Sharing/web push privacy, mobile web shell, DESIGN.md |
| 4 UI patterns | View navigation/drilldowns, CRUD completeness, user action feedback |
| 5 Process | Consumer integration, authoring project rules, OKF workflow, Harness2 proposals |

Pin **one release tag** per consumer repo so agents stay consistent.

## Harness rules (v0.14.0)

| Harness Rule | File | APM `applyTo` (summary) |
|--------------|------|-------------------------|
| Agent Principles | `okf/harness-rules/agent-principles.md` | `**` |
| English Language | `okf/harness-rules/english-language.md` | `**` |
| Instruction Following | `okf/harness-rules/instruction-following.md` | `**` |
| Communication | `okf/harness-rules/communication.md` | `**` |
| Coding Principles | `okf/harness-rules/coding-principles.md` | `**` |
| Context Reasoning | `okf/harness-rules/context-reasoning.md` | `**` |
| Quality Gates (template) | `okf/harness-rules/quality-gates.md` | `**` |
| Hard Invariants | `okf/harness-rules/hard-invariants.md` | rules / invariants / workflows / hooks |
| Data Migration Safety | `okf/harness-rules/data-migration-safety.md` | `**` |
| Loop and Cost Budgets | `okf/harness-rules/loop-and-cost-budgets.md` | `**` |
| OKF Knowledge Workflow | `okf/harness-rules/okf-knowledge-workflow.md` | `okf/**` |
| Domain Logic First | `okf/harness-rules/domain-logic-first.md` | lib + test scripts |
| Sharing Privacy | `okf/harness-rules/sharing-privacy.md` | acl / invite / membership |
| Web Push Privacy | `okf/harness-rules/web-push-privacy.md` | push / SW / notifications |
| Mobile Web Shell | `okf/harness-rules/mobile-web-shell.md` | tsx/jsx/css / shell / nav |
| DESIGN.md Visual Identity | `okf/harness-rules/design-md.md` | DESIGN.md + UI/CSS |
| View Navigation and Drilldowns | `okf/harness-rules/view-navigation-and-drilldowns.md` | routes / views |
| List and Catalog UX | `okf/harness-rules/list-catalog-ux.md` | list/catalog pages |
| Interactive CRUD Completeness | `okf/harness-rules/interactive-crud-completeness.md` | UI components |
| User Action Feedback | `okf/harness-rules/user-action-feedback.md` | UI components |
| Integration Path Verification | `okf/harness-rules/integration-path-verification.md` | `**` |
| CLI Agent Friendly | `okf/harness-rules/cli-agent-friendly.md` | CLI paths |
| Secrets and Crypto Hygiene | `okf/harness-rules/secrets-and-crypto-hygiene.md` | env, deploy, `okf/security` |
| Safety-Critical Hardware Prototypes | `okf/harness-rules/safety-critical-hardware-prototypes.md` | hardware / schematic / wiring / enclosure |
| Agentic CAD and Print Validation | `okf/harness-rules/agentic-cad-print-validation.md` | CAD / STL / 3MF / STEP / enclosure |

**Project rules** (domain, stack, commands) stay in the consumer repo. Pair via [Authoring Project Rules](okf/guides/authoring-project-rules.md). Product visual tokens live in the consumer’s root **`DESIGN.md`**.

### Guides and skills

| Artifact | Path |
|----------|------|
| Consumer Integration | `okf/guides/consumer-integration.md` |
| Consumer Harness Policy | `okf/guides/consumer-harness-policy.md` |
| Harness targets / `.agents` | `okf/concepts/agents-directory-layout.md` |
| Applying DESIGN.md | `okf/guides/design-md-application.md` |
| Authoring Project Rules | `okf/guides/authoring-project-rules.md` |
| Living Project Summary | `okf/guides/living-project-summary.md` |
| OKF Bundle Operations | `okf/guides/okf-bundle-operations.md` |
| Agent Engineering Skills | `okf/guides/agent-engineering-skills.md` |
| Ship User-Visible Changes | `okf/guides/ship-user-visible-changes.md` |
| Post-Quantum Readiness | `okf/guides/post-quantum-readiness.md` |
| Crypto Inventory Template | `okf/guides/crypto-inventory-template.md` |
| Harness Evaluation concept | `okf/concepts/harness-evaluation.md` |
| Evaluating Harness Behavior | `okf/guides/evaluating-harness-behavior.md` |
| Harness eval schema | `evals/README.md` |
| Skill: integrate consumer | `.apm/skills/integrating-development-harness/` |
| Skill: DESIGN.md | `.apm/skills/authoring-design-md/` |
| Skill: project rules | `.apm/skills/authoring-project-rules/` |
| Skill: hard invariants | `.apm/skills/authoring-invariants/` |
| Skill: planning/specification | `.apm/skills/planning-and-specifying-changes/` |
| Skill: OKF baseline | `.apm/skills/capturing-okf-baseline/` |
| Skill: OKF update | `.apm/skills/updating-okf-knowledge/` |
| Skill: OKF validate | `.apm/skills/validating-okf-bundle/` |
| Skill: living summary | `.apm/skills/maintaining-living-project-summary/` |
| Skill: build skills from patterns | `.apm/skills/building-skills-from-patterns/` |
| Skill: maintain package | `.apm/skills/harness-rules/` |
| Skill: Harness2 proposal | `.apm/skills/harness2-improvement-proposal/` |
| Skill: evaluate harness behavior | `.apm/skills/evaluating-harness-behavior/` |
| Skill: mains hardware review | `.apm/skills/reviewing-mains-hardware-prototype/` |
| Skill: print-part validation | `.apm/skills/validating-parametric-print-parts/` |

All documentation in this package is **English**.

## Harness evals

`evals/` adds the behavioral evaluation layer: context budgets, eight live-agent scenario definitions, enforcement classification, and a normalized trace evaluator. CI runs the deterministic artifact/self-test layer through `apm run validate`.

```bash
python3 scripts/evaluate-harness.py --self-test
python3 scripts/evaluate-harness.py --trace /path/to/trace.jsonl --scenario quality-gate-before-commit
```

Live-agent runners are intentionally outside this release: record traces with one inexpensive reference harness first and compare aggregate results before expanding a model matrix. Schema and operating rules: [evals/README.md](evals/README.md).

## Setup

```bash
curl -sSL https://aka.ms/apm-unix | sh
python3 -m pip install --user -r requirements-dev.txt
apm install
apm compile --validate   # frontmatter + structure; no writes with --validate
```

Pinned harnesses for this package (see `targets:` in `apm.yml`): Cursor, Claude, Copilot, Codex, Gemini, OpenCode, Windsurf (Devin Desktop).

## Consumer project

```yaml
name: my-app
version: 0.0.0
targets:
  - cursor
dependencies:
  apm:
    - BigAl42/development-harness#v0.14.0   # preferred: pin a release
    # - BigAl42/development-harness#latest  # floating tip (moves on each release)
  mcp: []
```

```bash
apm install              # deploys harness rules to declared targets
apm compile              # writes AGENTS.md / CLAUDE.md / GEMINI.md as needed
apm compile --validate   # CI-friendly check without writing
```

UI consumers: add repo-root `DESIGN.md` ([Google Labs format](https://github.com/google-labs-code/design.md)) via skill `authoring-design-md`.

## Maintenance

1. Edit harness rule in `okf/harness-rules/` (`type: Harness Rule`)
2. Mirror `.apm/instructions/` — set a **narrow `applyTo`** for situational rules; keep `**` only for always-on principles
3. Run `apm run validate` (APM structure, OKF/link validation, artifact evals, context budgets)
4. Run `apm install` — targets are regenerated
5. **Release (required when `apm.yml` `version` / consumer pin changes):** merge first, then create and push an **annotated Git tag** `vX.Y.Z` on that merge commit. Consumers use `BigAl42/development-harness#vX.Y.Z`; APM clones with `--branch=vX.Y.Z`. A version bump in `apm.yml` **without** a matching tag on GitHub makes `apm install` fail (often reported as a vague network/HTTPS error). Verify: `git ls-remote --tags origin refs/tags/vX.Y.Z`.
6. The `update-latest` workflow moves floating `latest` automatically when the pushed `vX.Y.Z` tag is the highest SemVer tag.

Details: [Harness Deployment — producer release](okf/reference/harness-deployment.md#producer-release-semver-tag)

## Links

- [Consumer Integration](okf/guides/consumer-integration.md)
- [Applying DESIGN.md](okf/guides/design-md-application.md)
- [DESIGN.md Spec](https://github.com/google-labs-code/design.md)
- [Harness Deployment](okf/reference/harness-deployment.md)
- [OKF v0.2 Spec](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md)
- [Microsoft APM](https://microsoft.github.io/apm/)
