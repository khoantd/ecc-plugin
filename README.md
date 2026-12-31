# ECC Custom (9-Role SDLC Edition) — Antigravity Plugin

A customized, full-lifecycle **Agile / Scrum Engineering Harness** (`plugins/ecc-custom`) for Antigravity, built on top of [`affaan-m/ECC`](https://github.com/affaan-m/ECC). Keep this folder named `ecc-custom` so it can coexist cleanly alongside upstream `affaan-m/ECC` (`"name": "ecc"`).

- **80 SDLC Skills** (`skills/`) — from market discovery, PR/FAQs, and PRDs through DDD/system design, TypeScript/React/Next.js builds, Playwright/k6/chaos QA, AppSec review, CI/CD, and SRE ops.
- **9 Reusable Role Subagents** (`agents/ecc-*.md`) — clear single-owner boundaries across Phases `0A` through `5`, plus cross-phase `EM` governance.
- **Input-Quality-First Model Routing** — invest flagship reasoning (`Gemini Neon (High)`) in high-ambiguity definition, architecture, and audit stages (~15–20% of tokens) so downstream execution on frozen specs runs cleanly on `Gemini Helium (High)`.
- **5-Gate Maker-Checker Sign-Off Chain** — *Maker ≠ Checker*; developers never self-approve their own code.
- **Source of Truth:**
  - Full operating manual (RACI, tracks, overlap matrix, ceremonies, model tiers): [`HOW-WE-WORK.md`](HOW-WE-WORK.md)
  - Always-on engineering rules & zero-conflict charters: [`rules/AGENTS.md`](rules/AGENTS.md)

---

## Quick Install

Clone this repository into your Antigravity plugins directory as `ecc-custom`:

```bash
git clone https://github.com/noahpetshop89-dev/ecc-plugin.git ~/.gemini/config/plugins/ecc-custom
```

On Windows (PowerShell):

```powershell
git clone https://github.com/noahpetshop89-dev/ecc-plugin.git "$env:USERPROFILE\.gemini\config\plugins\ecc-custom"
```

### Installing Upstream `affaan-m/ECC` Alongside `ecc-custom`

To pull the full upstream [`affaan-m/ECC`](https://github.com/affaan-m/ECC) distribution (`ecc-universal`, containing all upstream skills, agents, hooks, and CLIs) without colliding with `ecc-custom`:

```bash
npm i -g ecc-universal
```

This provides the `ecc`, `ecc-universal`, `ecc-install`, `ecc-memory-mcp`, `ecc-plan-canvas`, and `ecc-control-pane` CLIs globally.

---

## The 9-Role SDLC Team (`agents/`)

| Phase | Subagent | Mandate |
| :---: | :--- | :--- |
| **0A** | [`ecc-biz-stakeholder.md`](agents/ecc-biz-stakeholder.md) | Market/domain discovery, unit economics & vertical skill discovery (`find-skills`) |
| **0B** | [`ecc-po.md`](agents/ecc-po.md) | PR/FAQs, positioning, roadmap, Sprint Goal & Gate 4 Business UAT |
| **1** | [`ecc-ba.md`](agents/ecc-ba.md) | Product briefs, PRD/SRS, Mermaid diagrams, stories (Given-When-Then AC) & RTM |
| **2** | [`ecc-solution-designer.md`](agents/ecc-solution-designer.md) | DDD, system design, DB schema, contracts, threat map, SLOs, ADRs & Gate 2 conformance |
| **3A** | [`ecc-be-dev.md`](agents/ecc-be-dev.md) | APIs, repositories, Zod validation, zero-downtime migrations & TDD tests |
| **3B** | [`ecc-fe-dev.md`](agents/ecc-fe-dev.md) | Accessible React/Next.js UI, tokens, state, perf & component tests |
| **4** | [`ecc-qe.md`](agents/ecc-qe.md) | Test strategy, RTM gates, API/k6/chaos/Playwright E2E, click-path & AppSec (Gate 3) |
| **5** | [`ecc-devops.md`](agents/ecc-devops.md) | Gate 1 SAST/CI, feature flags, Docker/IaC, runbooks, incidents & Gate 5 release |
| **All** | [`ecc-em.md`](agents/ecc-em.md) | Standups, capacity forecasting, DORA metrics, 15–20% tech-debt budget & retros |

## 5-Gate Maker-Checker Sign-Off Chain

1. **Gate 1 · Automated Guardrails** (`ecc-devops` / CI) — `typecheck`, tests, SAST/lint, `<800` lines/file, zero `as any` / `console.log` / boundary leaks.
2. **Gate 2 · Code & Design Conformance** (`ecc-solution-designer`) — coding format + exact match to ADRs, contracts, schema, threats & `DESIGN.md`.
3. **Gate 3 · Requirement, QA & Security** (`ecc-qe`) — FR→code→test RTM, OWASP/auth/PII review, click-path & worst-case UI audits.
4. **Gate 4 · Business UAT Sign-Off** (`ecc-po` + `ecc-ba` on T3) — verifies live behavior meets Sprint Goal, ACs & non-goals.
5. **Gate 5 · Release & Final Sign-Off** (`ecc-devops` → **User**) — confirms Gates 1–4 green, docs/runbook updated, rollback ready → explicit human approval to ship.

---

## Related Companion Plugins & Skills (Install via `/find-skills`)

This repository intentionally stays focused on the **ECC plugin itself** (no heavy third-party assets or external plugin bundles). Use **`/find-skills`** (`npx skills find` / `npx skills add`) or the **Antigravity Plugins Manager** to install the companion plugins and skills orchestrated by [`HOW-WE-WORK.md`](HOW-WE-WORK.md) and [`rules/AGENTS.md`](rules/AGENTS.md):

| Companion | Skills / Components | Role in ECC |
| :--- | :--- | :--- |
| **Stitch** (`stitch` plugin + `stitch` CLI skill) | `explore-designs`, `edit-design`, `code-to-design`, `design-md`, `design-to-code` | Visual mockups, multi-option canvas & `DESIGN.md` extraction |
| **Taste** (`taste-skill`) | `design-taste-frontend`, `taste-copywriting` | Aesthetic craft, layout, anti-slop & UX copy |
| **Emil** (`emil`) | `emil-design-eng`, `choreograph`, `gestures`, `mobile-native`, `break-ui`, `fix-layout-shift`, `ui-research` | Motion, haptics, mobile ergonomics & CLS/worst-case UI audits |
| **Find Skills** (`find-skills`) | `find-skills` | Dynamic vertical & domain skill discovery (Phase 0A `ecc-biz-stakeholder`) |
| **GitHub** (`github`) | `github` (`gh` CLI & API workflows) | PRs, Actions CI/SAST debugging & Git Data API workflows (`ecc-devops`) |
| *(Optional)* **Mobbin** (`mobbin`) | `search`, `redesign-screen`, `best-practices` | Real-app UI reference patterns & redesign inspiration |
| *(Optional)* **Graphify** (`graphify`) | `graphify` | Knowledge-graph indexing across codebases & documentation |

> **Tip:** To discover or install any companion or domain-specific vertical skill dynamically, invoke `/find-skills` or run:
> ```bash
> npx skills find <topic>
> npx skills add <owner/repo>
> ```

---

## Attribution

Based on [`affaan-m/ecc`](https://github.com/affaan-m/ecc) by Affaan Mustafa. See [`plugin.json`](plugin.json) for plugin metadata.
