# Harness2 proposal: OKF skills, list UX rules, agent-engineering bundle

## Implementation status (2026-12-04)

| Item | Shipped |
|------|---------|
| P0 OKF skills + `maintaining-living-project-summary` | **v0.8.0** |
| P1 `list-catalog-ux`, `building-skills-from-patterns` | **v0.8.1** |
| P2 `form-overlays-on-lists`, view-navigation ops IA | **v0.8.1** |
| P3 Agent engineering bundle | **v0.9.0** |
| `mobile-web-shell` sharpen (tabs, decimals, dropdowns) | **v0.9.1** (in progress) |
| `user-action-feedback` extra bullet | backlog — monitor TE |
| Consumer dedupe OKF + kredit agent skills | done in consumers |

---

- **Consumer repo:** cross-scan — energy-tracker, kredit-tracker, hetzner-cloud-agent-dev, kassensystem, project-tracker, trading-engine (+ 4 others with no promotion candidates)
- **Task summary:** Audited all workspaces with `apm.yml` for local `.cursor/skills` and non-harness `.cursor/rules`; mapped overlaps, gaps, and promotion boundaries vs. `development-harness` v0.7.3.
- **Evidence:** Local skills in kredit-tracker (18), project-tracker (8), trading-engine (7), OKF trio in 3 repos; rules `form-modal-pattern`, `list-page-ux`, `pwa-navigation-ia`, `pwa-mobile-forms`; playbook `living-project-summary` without APM skill; harness rules already cite kassensystem view-architektur and TE `pwa-user-feedback`.

## Release framing

**Suggested tag:** `v0.8.0` (new skills + 1–2 rules + optional sharpen; consumer pin bump).

| Priority | Item | Type |
|----------|------|------|
| P0 | OKF skill trio | 3× `.apm/skills/` |
| P0 | `maintaining-living-project-summary` | skill |
| P1 | `list-catalog-ux` | new harness rule |
| P1 | `building-skills-from-patterns` | skill |
| P2 | `form-overlays-on-lists` | guide (or tier-4 rule) |
| P2 | Sharpen `view-navigation-and-drilldowns` | harness rule |
| P3 | Agent-engineering skill bundle | 12–15 skills (subfolder) |
| — | Sharpen `user-action-feedback` / `mobile-web-shell` | minor; mostly covered |

---

## Findings

### 1. OKF operational skills (gap vs. `okf-knowledge-workflow`)

- **Pattern observed:** Rule `okf-knowledge-workflow` tells agents *when* to read/update OKF; consumers duplicated three **procedural** skills under `.cursor/skills/` with repo-specific validator paths and folder lists.
- **Recommended outcome:** **3 new harness skills** + cross-link from `okf-knowledge-workflow` guide footer.
- **sources:** `energy-tracker/.cursor/skills/*`, `kredit-tracker/.cursor/skills/*`, `hetzner-cloud-agent-dev/.cursor/skills/*`
- **Consumer boundary:** Domain folder names, `scripts/test-okf-bundle.ts` vs. `npm run test:okf`, German UI harvest paths.

**APM files (draft):**

- `.apm/skills/capturing-okf-baseline/SKILL.md`
- `.apm/skills/updating-okf-knowledge/SKILL.md`
- `.apm/skills/validating-okf-bundle/SKILL.md`
- Optional: `okf/guides/okf-bundle-operations.md` (index of the three skills)

**SKILL outline — `capturing-okf-baseline`**

```yaml
---
name: capturing-okf-baseline
description: >-
  Bootstrap or fully resync an English OKF v0.2 bundle under okf/. Use for
  first-time OKF, post-architecture reset, or when many domains are stale.
user-invocable: true
---
```

Sections:

1. **When to use** — full resync vs. incremental (`updating-okf-knowledge`).
2. **Layout** — `okf/index.md`, `okf/log.md`, domain folders + per-folder `index.md` (no product-specific folder list; “mirror product domains”).
3. **Harvest** — `AGENTS.md`, project rules, pure libs, schema/migrations, tests as specs; no secrets.
4. **Concept frontmatter** — `type`, `title`, `description`, `resource`, `tags`, `status`, `sources`, `generated`.
5. **Indexes + log** — wire all `index.md`; append English entry to `log.md`.
6. **Validate** — detect project command: `package.json` scripts, `scripts/test-okf-bundle.*`, or `validating-okf-bundle` skill.
7. **Boundary** — OKF does not replace project rules or end-user handbook.

**SKILL outline — `updating-okf-knowledge`**

```yaml
---
name: updating-okf-knowledge
description: >-
  Incrementally update okf/ after schema, ACL, metrics, or domain-boundary
  changes. Use when finishing architectural work or when rules/AGENTS.md changed.
user-invocable: true
---
```

Sections:

1. **When to use / skip** (typo-only).
2. **Diff scope** — branch vs. main; list affected domains.
3. **Edit concepts** — refresh body from code; update `sources`, `generated.at`, `deprecated` if needed.
4. **Indexes + log** — same PR as code when architectural.
5. **Validate** — delegate to `validating-okf-bundle`.
6. **Boundary** — hard project rules override stale OKF; fix concept in same change.

**SKILL outline — `validating-okf-bundle`**

```yaml
---
name: validating-okf-bundle
description: >-
  Run the repo's OKF bundle validator before merge. Use when editing okf/ or
  OKF-related PRs.
user-invocable: true
---
```

Sections:

1. **Detect validator** — `npm run test:okf`, `npx tsx scripts/test-okf-bundle.ts`, or documented equivalent in `AGENTS.md`.
2. **Typical checks** (technology-neutral): root catalog, `log.md` only at root, frontmatter `type` + `sources`, domain indexes linked.
3. **Fix loop** — parse stderr; fix links and frontmatter before merge.
4. **Boundary** — custom validators stay documented in project `AGENTS.md`.

---

### 2. Living project summary → skill

- **Pattern observed:** Playbook `okf/guides/living-project-summary.md` exists; kassensystem still carries German always-on rule `app-uebersicht-aktuell-halten.mdc` with the same intent.
- **Recommended outcome:** **new skill** `maintaining-living-project-summary` (playbook stays source); optional one-line sharpen in `authoring-project-rules` skill.
- **sources:** `kassensystem/.cursor/rules/app-uebersicht-aktuell-halten.mdc`, `okf/guides/living-project-summary.md`
- **Consumer boundary:** filename (`APP_OVERVIEW.md` vs. `ARCHITECTURE.md`), language of the doc, handbook paths.

**SKILL outline**

```yaml
---
name: maintaining-living-project-summary
description: >-
  Keep a short root architecture overview current when navigation, roles, domain
  APIs, or quality gates change. Use alongside living-project-summary playbook.
user-invocable: true
---
```

Sections: **When to update** (bullets from playbook); **Quality** (<120 lines, bullets, stable paths); **Mini checklist** after edits; **Do not** duplicate handbook or OKF depth.

---

### 3. `list-catalog-ux` (new harness rule, tier 4)

- **Pattern observed:** `project-tracker/.cursor/rules/list-page-ux.mdc` + `form-modal-pattern.mdc` encode reusable list/catalog UX; harness has drilldowns and CRUD but not **list toolbar + row layout** defaults.
- **Recommended outcome:** **new rule** `list-catalog-ux.md`
- **Proposed harness text (draft):**

```markdown
# List and Catalog UX

For entity list and catalog screens (tables, cards, searchable inventories).

## Toolbar

- Primary search visible with clear placeholder (what fields are searchable).
- Secondary filters in a collapsible region; show active filter count in the summary control.
- Primary create action as a single visible control — not buried in scroll.

## Rows

- Prefer a dedicated row/card component over inline mega-markup.
- Small viewports: single column; primary actions below content with touch-sized targets.
- Status via consistent visual tokens (read DESIGN.md or project tokens first).

## Forms on list pages

- Default: create/edit in an overlay (sheet/modal) opened from the toolbar — not a permanent large form above the list.
- Exceptions: full-route forms, inline live controls, embedded quick-create in pickers.

## Boundary

Component names, CSS classes, handbook scripts, and locale belong in project rules.
```

- **APM mapping:** `harnessRule: list-catalog-ux`, `applyTo: "**/*Page.*", "**/*List*", "**/*Catalog*"` (tune per consumer; or broad `src/**` with `alwaysApply: false` in instruction mirror).
- **sources:** `project-tracker/.cursor/rules/list-page-ux.mdc`

---

### 4. Form overlays on lists (guide, not duplicate rule)

- **Pattern observed:** Skill `modal-sheet-pattern` + rule `form-modal-pattern` are highly project-path specific but the **pattern** (portal, Escape, scroll lock, one state) is portable.
- **Recommended outcome:** **new guide** `okf/guides/form-overlays-on-lists.md` (link from `list-catalog-ux` Boundary); **do not** mandate a single component name.
- **Proposed guide bullets:** one open state; portal to document root; dismiss on backdrop/Escape; disable dismiss during async submit; reset form keys on create/edit switch; reference `mobile-web-shell` for iOS.
- **sources:** `project-tracker/.cursor/skills/modal-sheet-pattern/SKILL.md`, `form-modal-pattern.mdc`
- **Consumer boundary:** `BudgetEditorOverlay` vs. `ModalSheetPortal` naming stays local.

---

### 5. Ops overview information architecture (sharpen `view-navigation-and-drilldowns`)

- **Pattern observed:** `trading-engine/.cursor/rules/pwa-navigation-ia.mdc` — when a domain earns its own tab; overview-first layout; no full-page modals for pool settings.
- **Recommended outcome:** **sharpen** existing rule (new `## Operations and settings IA` section).
- **Proposed addition (draft):**

```markdown
## Operations and settings IA

- Give a first-class navigation destination when operators repeatedly check live status, adjust settings while viewing that status, and burying the flow under unrelated config forces excessive scrolling.
- Overview screens: summary counts first, inline controls on the same surface, detail lists below — not a manual-style wall of prose.
- Do not use page-covering dialogs for routine tuning (concurrency, filters); reserve modals for focused create/edit flows.
- Destructive actions still use explicit confirm patterns (see interactive-crud-completeness).
```

- **sources:** `trading-engine/.cursor/rules/pwa-navigation-ia.mdc`
- **Consumer boundary:** tab names, German copy, PocketBase collections.

---

### 6. `building-skills-from-patterns` (meta skill)

- **Pattern observed:** kredit-tracker promotes repeated workflows into `.cursor/skills/`; aligns with Harness2 and `authoring-project-rules`.
- **Recommended outcome:** **new harness skill**; mention in `harness2-improvement-proposal` skill Related section.
- **sources:** `kredit-tracker/.cursor/skills/building-skills-from-patterns/SKILL.md`
- **Consumer boundary:** `.cursor/skills` vs. `.agents/skills` per consumer policy; awesome-cursor-skills catalog optional.

**SKILL outline:** When to trigger (3× same sequence); slug naming; SKILL frontmatter template; validate description match; pointer to producer PR if pattern is harness-wide.

---

### 7. Agent-engineering skill bundle (optional P2 package)

- **Pattern observed:** kredit-tracker maintains ~15 generic agent skills nowhere else; high duplication risk as more consumers copy them.
- **Recommended outcome:** **guide** `okf/guides/agent-engineering-skills.md` listing bundled skills + **subfolder** `.apm/skills/agent-engineering/<name>/SKILL.md` *or* separate lightweight APM package later.
- **Candidates to import (sanitize paths):**

| Skill | Notes |
|-------|--------|
| systematic-debugging | Keep as-is |
| writing-tests | Framework-detect section stays generic |
| grinding-until-pass | Cap iterations; no Cursor-hooks section or move to guide |
| verifying-in-browser | MCP browser optional |
| creating-pr | `gh` generic |
| writing-commit-messages | generic |
| reviewing-code / parallel-code-review | merge or keep both |
| auto-type-checking | generic |
| responsive-testing / accessibility-auditing / api-smoke-testing | generic |
| auditing-security | generic checklist |
| suggesting-skills | strip repo-specific skill table; point to bundle index |

- **Not in bundle:** `merge-and-deploy` (Hetzner-specific until generalized).
- **Consumer boundary:** consumers may delete local copies after pin bump; keep domain skills local.

---

### 8. Sharpen `mobile-web-shell` (minor)

- **Pattern observed:** `pwa-mobile-forms.mdc` adds non-sticky tabs, decimal locale parsing, full-width typeaheads.
- **Recommended outcome:** **sharpen** — add bullets: avoid sticky tab bars that obscure scrolling fields; locale-aware decimal parsing in domain layer; dropdowns anchor under field.
- **sources:** `trading-engine/.cursor/rules/pwa-mobile-forms.mdc`
- **Note:** 16px inputs and 44px targets already present — diff is small.

---

### 9. Sharpen `user-action-feedback` (optional / low)

- **Pattern observed:** TE rule adds PB-specific `pbErrorMessage`, queue `_last_error` — mostly already generalized in harness v0.7.
- **Recommended outcome:** **no change** unless consumers still see silent queue ack; optional one bullet on **surfacing last host/worker error on originating screen**.
- **sources:** `trading-engine/.cursor/rules/pwa-user-feedback.mdc`

---

### 10. Explicit consumer-only (no harness action)

Document in proposal archive only:

- All `credit-tracker-*`, `trading-engine-conventions`, `pb-te-route`, HA rules, `trade-republic-mcp`, `feature-ship-when-done`, musicmaker `python-venv`, project-tracker deploy/angebote skills.
- `integrating-development-harness`: after v0.8, list new skills in README consumer table.

---

## Suggested harness PR scope (v0.8.0)

### New / changed files

| Path | Action |
|------|--------|
| `okf/harness-rules/list-catalog-ux.md` | add |
| `okf/harness-rules/view-navigation-and-drilldowns.md` | sharpen § Ops IA |
| `okf/harness-rules/mobile-web-shell.md` | optional sharpen |
| `okf/guides/form-overlays-on-lists.md` | add |
| `okf/guides/okf-bundle-operations.md` | add (index) |
| `okf/guides/agent-engineering-skills.md` | add (P2) |
| `.apm/instructions/list-catalog-ux.instructions.md` | add |
| `.apm/skills/capturing-okf-baseline/SKILL.md` | add |
| `.apm/skills/updating-okf-knowledge/SKILL.md` | add |
| `.apm/skills/validating-okf-bundle/SKILL.md` | add |
| `.apm/skills/maintaining-living-project-summary/SKILL.md` | add |
| `.apm/skills/building-skills-from-patterns/SKILL.md` | add |
| `.apm/skills/agent-engineering/**` | add (P2 batch) |
| `okf/index.md` | link new rule + guides |
| `okf/reference/apm-mapping.md` | row for `list-catalog-ux` |
| `okf/log.md` | release note |
| `apm.yml` | `0.8.0` |
| `README.md` | skill count + tier table |

### Validation

```bash
cd development-harness
apm compile --validate --local-only
```

### Tag

`v0.8.0` annotated; move `latest` after merge.

---

## Consumer migration (after harness release)

1. Bump `apm.yml` pin to `#v0.8.0`; `apm install --runtime cursor --force`.
2. **Dedupe:**
   - Remove duplicated OKF skills from `.cursor/skills/` when identical (keep under `.agents/skills/` from APM).
   - Thin `list-page-ux.mdc` / `form-modal-pattern.mdc` to globs + local paths only; reference harness `list-catalog-ux`.
   - kassensystem: replace prose in `app-uebersicht-aktuell-halten` with pointer to skill + playbook (German filename OK).
3. kredit-tracker: optional removal of agent-engineering duplicates if bundle ships in 0.8.
4. Commit lockfile + any thinned project rules; run Harness2 again if friction remains.

---

## Implementation checklist (producer)

- [ ] OKF skill trio text English; no Gapclose-only folder names in normative steps
- [ ] `list-catalog-ux` has Boundary + `sources:`
- [ ] `view-navigation` sharpen does not mention PocketBase/PWA paths
- [ ] Agent bundle skills stripped of kredit-tracker-only paths
- [ ] `apm compile --validate --local-only` green
- [ ] README skill list: 5 → 10+ (depending on P2)
- [ ] Consumer pin rollout (8 repos) scheduled

## Phased delivery option

If 0.8.0 should stay small:

- **v0.8.0:** P0 only (4 skills + okf-bundle-operations guide)
- **v0.8.1:** `list-catalog-ux` + form guide + view-navigation sharpen
- **v0.9.0:** agent-engineering bundle

---

## Checklist (Harness2 quality bar)

- [x] Not stack-specific in normative bullets (drafts above)
- [x] No duplicate harness rule without merge plan (`form-modal` → guide, not second CRUD rule)
- [x] APM mapping drafted for `list-catalog-ux`
- [ ] User approval before implementing producer PR