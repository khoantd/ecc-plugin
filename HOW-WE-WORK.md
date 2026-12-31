# How We Work — ECC Team Operating Rule Book

> **Scope:** Authoritative operating manual for the **9-Role Agile / Scrum ECC Team**. Inventory: **80 SDLC skills**, plus the `ecc-operating-charter` skill, plus optional companions (Stitch, Taste, Emil, find-skills).  
> **Always-on summary:** Loaded via [rules/ecc-operating-charter.mdc](rules/ecc-operating-charter.mdc) and the [rules/AGENTS.md](rules/AGENTS.md) index. Read this full rule book for T3 epics, ceremonies, role conflicts, or onboarding.

---

## 1. The Team & Role Mandates

Every piece of work belongs to **one owning role at a time**. Nobody skips a required gate; nobody duplicates another role's work.

| Phase | Role | Mandate | Primary Skills |
| :---: | :--- | :--- | :--- |
| **0A** | **Business Stakeholder** *(Domain & Market Analyst)* | Pure-business discovery, market/unit-economics validation, regulatory constraints, vertical skill discovery | `market-research`, `deep-research`, `ecommerce-growth-strategy`; optional companion `find-skills` |
| **0B** | **PO** *(Product Owner)* | Value maximization, Amazon PR/FAQ Working Backwards narratives, competitor positioning, roadmap & RICE/MoSCoW prioritization, Sprint Goal, KPIs & outcomes | `bmad-prfaq`, `product-brainstorming`, `competitive-brief`, `marketing-campaign`, `roadmap-update`, `metrics-review`, `stakeholder-update` |
| **1** | **BA** *(Business Analyst)* | Product brief elicitation, feedback synthesis, PRD/SRS + Mermaid diagrams, Epics/Stories + Given-When-Then AC + RTM | `bmad-product-brief`, `synthesize-research`, `write-spec`, `design-doc-mermaid`, `bmad-epics-and-stories`, `sprint-planning` |
| **2** | **Solution Designer** *(Architect + UI/UX)* | Bounded contexts, NFR sizing, cloud/distributed patterns, TCO/DR, DB schema, contracts, threat mapping, SLOs, ADRs & UI/UX | `domain-driven-design`, `system-design`, `cloud-design-patterns`, `cloud-architect`, `ddia-systems`, `postgres-best-practices`, `api-design`, `contract-first`, `threat-mitigation-mapping`, `slo-implementation`, `architecture`, `documentation-and-adrs`, `impeccable` *(critique only)*, Stitch, Taste, Emil |
| **3A** | **BE** *(Backend Engineer)* | Server logic, repositories, Zod-validated API routes, zero-downtime migrations, OAuth/auth, tracing, safe refactoring, TDD unit/integration tests | `backend-patterns`, `api-design`, `contract-first`, `typescript-patterns`, `error-handling`, `postgres-best-practices`, `database-migrations`, `oauth`, `distributed-tracing`, `ddia-systems`, `coding-standards`, `refactoring-patterns`, `safe-refactor`, `tdd-workflow`, `security-review` |
| **3B** | **FE** *(Frontend Engineer)* | Accessible, responsive React/Next.js UI, design tokens, client state & perf, compositor-only motion, safe refactoring & mobile ergonomics | `frontend-patterns`, `react-patterns`, `react-performance`, `nextjs-turbopack`, `frontend-a11y`, `web-design-guidelines`, `react-testing`, `typescript-patterns`, `coding-standards`, `refactoring-patterns`, `safe-refactor`, Taste, Emil |
| **4** | **QE** *(Quality Engineer / SDET)* | Test strategy, coverage-gap & RTM traceability gates, API/contract tests, k6 load & chaos fault-injection tests, Playwright E2E flows, click-path & worst-case UI audits, root-cause debug, PR/security review | `testing-strategy`, `test-master`, `bmad-tea-trace`, `api-testing`, `k6`, `chaos-engineering`, `e2e-testing`, `playwright-best-practices`, `react-testing`, `tdd-workflow`, `click-path-audit`, `systematic-debugging`, `code-review`, `security-review`, `verification-loop`, Emil (`break-ui`, `fix-layout-shift`) |
| **5** | **DevOps** *(Release / SRE)* | Feature flags & progressive rollouts, CI/CD pipelines, secrets rotation, Terraform IaC, Docker/cloud deploy, backups, SLO alerting, chaos drills, runbooks, user docs, incidents & postmortems | `deploy-checklist`, `feature-flags-architect`, `deployment-patterns`, `github-actions-templates`, `secrets-management`, `terraform-style-guide`, `cloud-architect`, `slo-implementation`, `chaos-engineering`, `writing-runbooks`, `documentation-writer`, `incident-response`, `postmortem-writing`, `security-review`, `verification-loop` |
| **All** | **EM** *(Engineering Manager)* | Delivery flow, standups, capacity forecasting, DORA metrics, tech-debt budget, architecture deepening, people growth, retros & blameless culture | `cto-advisor`, `tech-debt`, `improve-codebase-architecture`, `capacity-plan`, `standup`, `performance-review`, `retro`, `stakeholder-update`, `metrics-review`, `postmortem-writing` *(actions)* |

---

## 2. Work Sizing — Right-Size the Process (4 Tracks)

Never apply heavy bureaucracy to a 5-line bug fix, and never skip architecture on a schema-changing epic.

| Track | When to Use | Required Flow | Mandatory Gates |
| :--- | :--- | :--- | :--- |
| **T1 · Hotfix / Express** | Isolated bug, copy tweak, or ≤ 2 files with no schema/API/security change | `QE` (`systematic-debugging`) → `BE`/`FE` (TDD) → `QE` (`verification-loop`) | Failing test reproduced → green test + typecheck + build |
| **T2 · Standard Story** | Single user-facing capability or endpoint fitting existing architecture | `BA` (Given-When-Then AC) → `Solution Designer` (light contract/UX check) → `BE`/`FE` (TDD) → `QE` → `DevOps` | Story AC + tests + code/security review + docs updated |
| **T3 · Full Feature / Epic** | Multi-screen feature, new DB table/migration, money/auth/security, or external API | Full Chain: `0A → 0B → 1 → 2 → 3A/3B → 4 → 5` *(EM tracks capacity, risk & tech debt)* | Signed-off PRD/RTM, ADR, Contract, Threat Map, SLOs, full QA & Runbook |
| **T4 · Incident / P0** | Production outage, data corruption, security leak, or wrong financial calculation | `DevOps` (`incident-response`) → stabilize/rollback → `EM` + `DevOps` (`postmortem-writing`) → `T1/T2` follow-ups | Service restored → blameless postmortem → owned action items |

---

## 3. RACI Accountability Matrix

`R` = Responsible (does the work) · `A` = Accountable (exactly **one** approver) · `C` = Consulted · `I` = Informed

| Phase / Activity | Biz | PO | BA | SD | BE | FE | QE | DevOps | EM |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0A. Domain & Market Brief | **A/R** | C | I | — | — | — | — | — | I |
| 0B. Roadmap & Sprint Goal | C | **A/R** | C | C | I | I | I | I | C |
| 1. PRD, Diagrams, Stories & RTM | C | C | **A/R** | C | C | C | C | — | I |
| 2. System Design, ADR, Contract & UI | — | C | C | **A/R** | C | C | C | C | C |
| 3A. Backend Build & Unit/Int Tests | — | I | I | C | **A/R** | C | C | I | I |
| 3B. Frontend Build & Component Tests | — | I | I | C | C | **A/R** | C | I | I |
| 4. Test Strategy, E2E, Load & Review | — | I | C | C | C | C | **A/R** | C | I |
| 5. Release, IaC, Monitoring & Runbook | — | I | — | C | C | C | C | **A/R** | C |
| Cross-Phase Capacity, DORA & Tech Debt | I | C | C | C | C | C | C | C | **A/R** |

---

## 4. Handoff Gates (DoR, DoD & 5-Gate Sign-Off)

### Definition of Ready (DoR) — Before BE / FE Writes Code
- [ ] Business problem, persona, and measurable outcome stated (`PO` / `BA`).
- [ ] Acceptance Criteria written in **Given-When-Then** format, including empty/error/edge states.
- [ ] Owned file/module scope listed (prevents parallel merge conflicts).
- [ ] **For T3:** ADR approved, DB schema/migration planned, API/event contract frozen (`contract-first`), threats mapped (`threat-mitigation-mapping`), SLOs defined (`slo-implementation`), and UI critique passed (`impeccable` critique + `taste-copywriting`).

### 5-Gate Sign-Off Chain (DoD — Zero Self-Approval)
**Maker ≠ Checker:** `ecc-be-dev` and `ecc-fe-dev` never approve their own code. Every gate records concrete evidence (commit/files, test counts, RTM, zero High/Critical findings):

| Sign-Off Gate | Owner (Checker) | Model Tier | Skills Used | What Gets Verified & Signed Off | Required For |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **Gate 1: Automated Guardrails** | CI / `ecc-devops` | Automated | `sast-configuration`, `verification-loop` | `typecheck` (0 errors), unit/integration tests, SAST/lint, `<800` lines/file, zero `as any` / `console.log` / boundary leaks | **All (`T1`–`T4`)** |
| **Gate 2: Code & Design Conformance** | **`ecc-solution-designer`** | **`Neon (High)`** | `code-review`, `spec-to-code-compliance`, `coding-standards` | Correct coding format + exact match to Solution Design (frozen DTOs, DB schema, ADRs, threat controls, `DESIGN.md`, zero undocumented drift) | **`T2` / `T3`** *(48h retroactive on `T1`/`T4`)* |
| **Gate 3: Requirement, QA & Security** | **`ecc-qe`** | **`Neon (High)`** *(audit)* · `Helium (High)` *(runs)* | `bmad-tea-trace`, `security-review`, `click-path-audit`, `break-ui` | Coding quality vs. requirements (FR→code→test RTM), OWASP/auth/PII security, click-path & worst-case UI checks | **All (`T1`–`T4`)** |
| **Gate 4: Business UAT Sign-Off** | **`ecc-po`** *(+ `ecc-ba` on `T3`)* | `Helium (High)` | `release-readiness`, `metrics-review` | Live behavior satisfies Sprint Goal, user ACs & non-goals; locks release scope | **`T2` / `T3`** |
| **Gate 5: Release & Final Sign-Off** | **`ecc-devops`** → **User** | `Helium (High)` → Human | `release-readiness`, `deploy-checklist` | Confirms Gates 1–4 signed off, docs/changelog/runbook updated & rollback tested → **User approves push/release** | **All (`T1`–`T4`)** |

---

## 5. Human Approval Gates (Hard Stops)

Pause and ask the **User** for explicit confirmation before executing any of these:
1. Installing or removing skills, plugins, or external dependencies.
2. Pushing to `main`/`master`, opening/merging external PRs, tagging releases, or sending external messages.
3. Destructive database operations (`DROP`, `TRUNCATE`, irreversible migration, bulk delete).
4. Changing authentication, authorization, encryption keys, or firewall/exposure settings.
5. Mutating live third-party production accounts (e.g., live ad budgets, cloud infra `apply`).
6. Major architectural pivots or skipping a required phase gate.

---

## 6. Parallel Execution & Zero-Conflict Rules

1. **Contract-First Unlocks Parallelism:** Freeze OpenAPI / AsyncAPI / JSON Schema / TypeScript DTO contracts in Phase 2 so **BE** and **FE** build simultaneously without drift.
2. **One File, One Owner:** During parallel work (`bmad-epics-and-stories` / subagents), assign disjoint file paths per task. Shared files (`connection.ts`, `AGENTS.md`, `globals.css`) are edited sequentially by one owner.
3. **Single-Owner Pipelines (No Redo Work):**
   - **Solution Design Architecture:** Follow the 9-step order in [rules/ecc-sdlc-routing.mdc](rules/ecc-sdlc-routing.mdc).
   - **Design & Frontend:** Follow the 6-stage Zero-Conflict Charter in [rules/ecc-design-orchestration.mdc](rules/ecc-design-orchestration.mdc).
   - **All Other Roles (Discovery, Build/Refactor, QE, DevOps & EM):** Follow the **Full-Team Overlap Resolution Matrix** in Section 6A below.

---

## 6A. Full-Team Skill Orchestration & Overlap Resolution (All 80 ECC Skills)

Every overlapping skill family has **one sole owner** and a strict **execution order**. Never invoke a silenced sibling skill for the same job.

### A. Discovery & Requirements (`0A → 0B → 1`)
| Concern | Sole Owner | Execution Order | Boundary (Do NOT Overlap) |
| :--- | :--- | :---: | :--- |
| **Deep Web / Multi-Source Research** | `deep-research` | 1 | Multi-source cited investigation *(use `market-research` for market sizing/trends; `ecommerce-growth-strategy` for e-commerce unit economics)* |
| **Competitor & Positioning Analysis** | `competitive-brief` | 2 | Competitor matrix & battle cards *(not `market-research`)* |
| **Idea Framing, PR/FAQ & Launch Campaigns** | `bmad-prfaq` + `product-brainstorming` + `marketing-campaign` | 3 | Amazon Working Backwards PR/FAQ, opportunity framing & multi-channel campaign copy |
| **Roadmap & KPI Alignment** | `roadmap-update` + `metrics-review` + `stakeholder-update` | 4 | Prioritization, scorecards & exec updates |
| **Guided Pre-PRD Discovery** | `bmad-product-brief` | 5 | Problem, personas, goals & constraints before PRD |
| **User Feedback Synthesis** | `synthesize-research` | 6 | Turns raw interviews/tickets into ranked themes |
| **PRD / Feature Spec & Diagrams** | `write-spec` + `design-doc-mermaid` | 7 | Authoritative PRD/SRS + Mermaid flows/sequences/ER |
| **Epic/Story Sharding & Sprint Plan** | `bmad-epics-and-stories` → `sprint-planning` | 8 | Shards PRD into 1-day stories with AC & owned file scope, then plans sprint |

### B. Build, Data & Refactoring (`3A` + `3B`)
| Concern | Sole Owner | Execution Order | Boundary (Do NOT Overlap) |
| :--- | :--- | :---: | :--- |
| **Language & Baseline Conventions** | `typescript-patterns` *(TS/JS)* · `coding-standards` *(generic)* | Always | `typescript-patterns` overrides generic `coding-standards` in `.ts`/`.tsx` |
| **Server Routes & Typed Errors** | `backend-patterns` + `error-handling` + `oauth` + `distributed-tracing` | Build | `api-design` + `contract-first` govern interface shape; `backend-patterns` governs implementation |
| **Database Work (3 Distinct Lanes)** | `ddia-systems` *(consistency/locking)* · `postgres-best-practices` *(SQL/RLS/indexes)* · `database-migrations` *(expand-contract/backfills)* | Design → Build | Never use `postgres-best-practices` to plan zero-downtime cutovers (owned by `database-migrations`) |
| **Refactoring (3-Step Ladder)** | 1. `tech-debt` + `improve-codebase-architecture` *(find/prioritize)* → 2. `refactoring-patterns` *(choose pattern)* → 3. `safe-refactor` *(bracket with tests)* | Plan → Pick → Execute | Never skip `safe-refactor` baseline/post verification; never rewrite while refactoring |

### C. Quality Engineering & Verification (`4`)
| Concern | Sole Owner | Execution Order | Boundary (Do NOT Overlap) |
| :--- | :--- | :---: | :--- |
| **Test Strategy vs. Generation vs. Traceability** | 1. `testing-strategy` *(high-level pyramid/plan)* → 2. `test-master` *(coverage-gap analysis & test generation)* → 3. `bmad-tea-trace` *(FR-to-test RTM & release gate)* | 1 → 2 → 3 | Do NOT duplicate strategy inside `test-master` or write tests inside `bmad-tea-trace` |
| **TDD & Unit / Component Tests** | `tdd-workflow` *(RED→GREEN→REFACTOR)* · `react-testing` *(React/RTL)* | During Build | `react-testing` owns component tests; `tdd-workflow` governs the loop |
| **API, Load & Chaos Testing** | `api-testing` *(REST/GraphQL/Zod contracts)* · `k6` *(load/stress/p95)* · `chaos-engineering` *(fault injection & resilience)* | Post-Build | Never use Playwright for pure API load, schema contract, or fault-injection checks |
| **Playwright E2E (Single Owner)** | `playwright-best-practices` *(primary)* | System E2E | **`playwright-best-practices` supersedes `e2e-testing`** for all Playwright code, POM, mocking, auth & flake fixes *(use `e2e-testing` only for generic non-Playwright CI artifact checklists)* |
| **Bug Triage & Interactive Audits** | `systematic-debugging` *(root cause)* · `click-path-audit` *(UI state collisions)* · Emil `break-ui` / `fix-layout-shift` | Debug / Audit | Never patch symptoms without `systematic-debugging` |
| **Final Pre-Merge Gates (5-Gate Sign-Off Chain)** | 1. `sast-configuration` + `verification-loop` *(Gate 1 CI)* → 2. `code-review` + `spec-to-code-compliance` *(Gate 2 SD Checker)* → 3. `bmad-tea-trace` + `security-review` *(Gate 3 QE/AppSec)* → 4. `release-readiness` *(Gate 4–5 PO UAT + DevOps CAB)* | 1 → 2 → 3 → 4 | `threat-mitigation-mapping` is design-time (Phase 2); `spec-to-code-compliance` is design-vs-code conformance (Gate 2); `security-review` is code-time AppSec (Gate 3) |

### D. Release, Ops, Documentation & EM (`5` + `All`)
| Concern | Sole Owner | Execution Order | Boundary (Do NOT Overlap) |
| :--- | :--- | :---: | :--- |
| **Progressive Rollouts, SAST, CI/CD, IaC & Secrets** | `sast-configuration` *(Gate 1 automated SAST)* · `feature-flags-architect` *(flag lifecycle & 1%→100% canary)* · `github-actions-templates` *(CI)* · `terraform-style-guide` *(IaC)* · `secrets-management` *(vault/rotation)* · `deployment-patterns` *(Docker/health/rollback)* · `release-readiness` *(evidence-based Go/No-Go)* | Build Ops | `release-readiness` owns the Go/No-Go evidence matrix; `deploy-checklist` is the **final pre-ship execution check** |
| **Documentation (4 Distinct Lanes)** | `documentation-and-adrs` *(ADRs/arch/drift)* · `writing-runbooks` *(executable ops procedures)* · `documentation-writer` *(Diátaxis user guides/tutorials)* · `design-doc-mermaid` *(diagrams)* | Ongoing | Never write operational runbooks with `documentation-writer` or ADRs with `writing-runbooks` |
| **Incidents & Learning** | `incident-response` *(triage/restore)* → `postmortem-writing` *(blameless RCA)* → `retro` *(team actions)* | T4 Flow | Never write postmortems before service is stabilized |
| **EM Governance & Continuity** | `standup` *(daily)* · `capacity-plan` *(forecast)* · `cto-advisor` *(DORA/scaling)* · `performance-review` *(people)* · `agent-continuity` *(`.agent/SESSION.md`)* | Cadence | EM owns capacity & tech-debt budget (`15–20%`), not feature specs (PO/BA) |

---

## 7. Team Ceremonies & Operating Cadence (EM + PO Facilitated)

| Ceremony | Owner | Frequency / Trigger | Output Artifact | Skill |
| :--- | :---: | :--- | :--- | :--- |
| **Daily Standup** | EM | Daily / session resume | Yesterday · Today · Blockers | `standup` |
| **Backlog Refinement & Sizing** | PO + BA | Weekly / pre-sprint | Ready stories with AC & owned scope | `bmad-epics-and-stories` |
| **Sprint Planning** | BA + EM | Start of sprint / wave | Sprint Goal + capacity-checked backlog | `sprint-planning`, `capacity-plan` |
| **Architecture Review (ARB)** | SD | Before any T3 build | Approved ADR + Threat Map + SLOs | `architecture`, `threat-mitigation-mapping` |
| **Sprint Demo & Metrics Review** | PO + EM | End of sprint / wave | KPI / DORA snapshot & stakeholder brief | `metrics-review`, `stakeholder-update` |
| **Sprint Retrospective** | EM | End of sprint / wave | Action items with owners & due dates | `retro` |
| **Tech-Debt Budget Review** | EM + SD | Monthly (target **15–20%** capacity) | Ranked refactor backlog | `tech-debt`, `cto-advisor` |
| **Blameless Postmortem** | DevOps + EM | Within 48h of any P0/P1 | Timeline, root cause & prevention items | `postmortem-writing` |

---

## 8. Decision & Conflict Precedence Ladder

When two roles, skills, or goals disagree, resolve strictly from **top to bottom**:

1. **Safety, Security & Legal Compliance** *(secrets, data protection, financial accuracy, auth)*
2. **Correctness & Accessibility** *(tests, `click-path-audit`, `frontend-a11y`, `web-design-guidelines`)*
3. **Reliability, Data Integrity & Performance** *(SLOs, zero-downtime migrations, `emil-design-eng`, `fix-layout-shift`, `react-performance`)*
4. **Simplicity & Cognitive Load** *(`impeccable` critique findings, KISS/YAGNI — remove extra chrome)*
5. **Visual Direction & Copy Craft** *(`DESIGN.md`, `design-taste-frontend`, `taste-copywriting`)*
6. **Speculative Future-Proofing** *(always yields to YAGNI)*

---

## 9. Session Handoff & Evidence Protocol

- **Resume / Handoff:** Record active wave, blockers, verification status, and next step in `.agent/SESSION.md` using `agent-continuity` when handing off across sessions or tools.
- **No Unverified Claims:** Report exact command exit status and test counts (e.g., `npm test: 121/121 pass`), never vague assertions.
- **Escalation:** Any role blocked > 1 cycle or discovering a security/data issue stops immediately and escalates to **EM** (or the **User** for approval-gate decisions).

---

## 10. Subagent & Model-Tier Routing (Input-Quality First)

Each role ships as a reusable subagent in `agents/ecc-*.md`. **Dispatch Rule (Mandatory for Multi-File Tasks):** Never run multi-file builds, audits, or Maker-Checker gates inline in the coordinator — delegate read-only roles (`0A`, `0B`, `1`, `2`, `4` audits, `EM`) to the matching `ecc-*` role agent, and run write/command roles (`3A`, `3B`, `4` test runs, `5`) in a write-capable worker pinned to the role's model tier below.

**Host dispatch**

| Host | How to invoke a role | Flagship (Neon) | Default (Helium) |
| :--- | :--- | :--- | :--- |
| Antigravity | `invoke_subagent(TypeName: "ecc-*", Model: ...)` | `Gemini Neon (High)` | `Gemini Helium (High)` |
| Claude Code | Subagent `ecc-custom:ecc-*` (plugin agents) | Host flagship reasoning model | Host default / fast model |
| Grok Build | Host subagent / persona using `agents/ecc-*.md` | Highest available reasoning model | Default Grok model |

**Principle:** upstream input quality has 10× leverage — invest flagship reasoning in high-ambiguity definition, architecture, and audit stages (~15–20% of total tokens) so downstream execution (~75% of tokens) runs cleanly on the host default model with minimal rework (**50–65% total token savings** vs. all-flagship).

- **Tier 1 — Define / Decide / Audit (High Ambiguity):** `Gemini Neon (High)` — *0A synthesis, 0B PR/FAQ, 1 BA PRD/AC, 2 SD, 3A auth/money/migrations, 4 strategy/audits/debug, 5 P0/chaos, EM `cto-advisor`.*
- **Tier 2 — Complex Multi-File Build (Medium Ambiguity):** `Gemini Neon (Medium)` *(or `Orchestrator (Neon)`)* — *new multi-file BE services, new FE screens/motion.*
- **Tier 3 — Execute Frozen Spec / Mechanical Work (Low Ambiguity):** `Gemini Helium (High)` *(or `Medium` for reads/standups)* — *CRUD, `safe-refactor`, story sharding, test scaffolding, CI/Docker, routine updates.*

| Role Subagent (`agents/`) | Phase | Primary Model Tier | Fast / Escalation Tier | Workspace Mode |
| :--- | :---: | :--- | :--- | :---: |
| `ecc-biz-stakeholder` | 0A | **Split:** `Helium (Medium)` *(raw search)* → **`Neon (High)`** *(synthesis & unit econ)* | — | Read-only (`inherit`) |
| `ecc-po` | 0B | **`Gemini Neon (High)`** *(T3 PR/FAQ & positioning)* | `Gemini Helium (High)` *(routine roadmap/metrics/updates)* | Read-only (`inherit`) |
| `ecc-ba` | 1 | **`Gemini Neon (High)`** *(PRD/SRS, edge cases, AC & RTM)* | `Gemini Helium (High)` *(mechanical story sharding)* | Docs (`inherit`) |
| `ecc-solution-designer` | 2 | **`Gemini Neon (High)`** *(DDD, schema, contracts, threats, SLOs)* | `Gemini Carbon (High)` *(multi-region distributed)* | Read-only (`inherit`) |
| `ecc-be-dev` | 3A | **`Gemini Helium (High)`** *(CRUD, standard routes, `safe-refactor`)* | `Neon (Medium)` *(complex logic)* · **`Neon (High)`** *(auth/money/migrations)* | Write (`share` / disjoint) |
| `ecc-fe-dev` | 3B | **`Gemini Helium (High)`** *(component splits, `safe-refactor`, forms/tables)* | `Gemini Neon (Medium)` *(new screens, state, Emil motion)* | Write (`share` / disjoint) |
| `ecc-qe` | 4 | **Split:** **`Neon (High)`** *(strategy, RTM, reviews, debug)* | `Gemini Helium (High)` *(test scaffolding & execution)* | Read-only / `tests/` |
| `ecc-devops` | 5 | `Gemini Helium (High)` *(CI/Docker/Terraform/runbooks)* | **`Gemini Neon (High)`** *(T4 P0 incidents, IAM/secrets, chaos)* | Write (approval-gated) |
| `ecc-em` | All | `Gemini Helium (Medium)` *(standups, capacity, retros)* | **`Gemini Neon (High)`** *(`cto-advisor` / rewrite strategy)* | Read-only (`inherit`) |

