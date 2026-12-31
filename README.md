# ECC Custom (9-Role SDLC Edition)

A customized, full-lifecycle **Agile / Scrum Engineering Harness** (`ecc-custom`) for **Antigravity**, **Claude Code**, and **Grok Build**, built on top of [`affaan-m/ECC`](https://github.com/affaan-m/ECC). Keep the install folder named `ecc-custom` so it can coexist with upstream `affaan-m/ECC` (`"name": "ecc"`).

- **80 SDLC skills** (`skills/`) — market discovery, PR/FAQs, and PRDs through DDD/system design, TypeScript/React/Next.js builds, Playwright/k6/chaos QA, AppSec review, CI/CD, and SRE ops
- **Host operating charter** (`skills/ecc-operating-charter/`) — session entry; loads matching [`rules/`](rules/) files on demand and [`HOW-WE-WORK.md`](HOW-WE-WORK.md) for T3, conflict, or onboarding
- **9 role subagents** (`agents/ecc-*.md`) — single-owner boundaries across phases `0A`–`5`, plus cross-phase `EM` governance
- **Input-quality-first model routing** — flagship reasoning for definition, architecture, and audit; host default model for frozen-spec execution. Antigravity uses Gemini Neon / Helium; Claude Code and Grok Build map those tiers to the host flagship and default models
- **5-gate Maker-Checker sign-off** — developers never self-approve their own code

**AI agents:** if the user asks you to install or load this plugin, follow [Installation for AI agents](#installation-for-ai-agents).

## Source of truth

| Document | Purpose |
| :--- | :--- |
| [`HOW-WE-WORK.md`](HOW-WE-WORK.md) | RACI, T1–T4 tracks, overlap matrix, ceremonies, model tiers. Load for T3, conflict, or onboarding |
| [`rules/AGENTS.md`](rules/AGENTS.md) | Short index of glob-scoped and on-demand rule files |
| [`rules/ecc-operating-charter.mdc`](rules/ecc-operating-charter.mdc) | Always-apply Grok Build / plugin rule |
| [`skills/ecc-operating-charter/SKILL.md`](skills/ecc-operating-charter/SKILL.md) | Portable session entry for every host |

## Layout

```text
ecc-plugin/
├── plugin.json                      # Antigravity / Agent Plugins
├── .claude-plugin/
│   ├── plugin.json                  # Claude Code plugin
│   └── marketplace.json             # Claude Code marketplace catalog
├── .cursor-plugin/
│   ├── plugin.json                  # Grok Build plugin (skills, agents, rules)
│   └── marketplace.json             # Grok Build marketplace catalog
├── skills/                          # 80 SDLC skills + ecc-operating-charter
├── agents/                          # ecc-*.md role subagents
├── rules/                           # charter + glob-scoped .mdc rules + AGENTS.md index
├── scripts/validate-plugin.py       # Packaging checks
├── HOW-WE-WORK.md
├── LICENSE
└── README.md
```

Plugin name on every host: **`ecc-custom`**.

---

## Quick install

Repository: [`https://github.com/khoantd/ecc-plugin`](https://github.com/khoantd/ecc-plugin)

### Antigravity

Clone into the Antigravity plugins directory as `ecc-custom`:

```bash
git clone https://github.com/khoantd/ecc-plugin.git ~/.gemini/config/plugins/ecc-custom
```

Windows (PowerShell):

```powershell
git clone https://github.com/khoantd/ecc-plugin.git "$env:USERPROFILE\.gemini\config\plugins\ecc-custom"
```

### Claude Code

Load this checkout for one session:

```bash
claude --plugin-dir "/path/to/ecc-plugin"
```

Or add the marketplace and install:

```bash
claude plugin marketplace add khoantd/ecc-plugin
claude plugin install ecc-custom@ecc-custom
```

Validate with `claude plugin validate .`.

After load:

- Skills: `/ecc-custom:<skill-name>` (example: `/ecc-custom:ecc-operating-charter`)
- Agents: `ecc-custom:ecc-po`, `ecc-custom:ecc-be-dev`, and the other `ecc-*` roles

### Grok Build

Grok Build loads the Agent Plugins manifest at the repo root (`plugin.json`) and the Grok Build manifest at [`.cursor-plugin/plugin.json`](.cursor-plugin/plugin.json). The Terminal UI also reads Claude Code plugin catalogs, so [`.claude-plugin/`](.claude-plugin/) works there as well.

**Agents Window (local test):** copy this repo to `~/.cursor/plugins/local/ecc-custom`. Symlinks that resolve outside that folder are skipped. Reload the window, then confirm skills, agents, and rules in Customize.

**Terminal UI:**

```bash
# one session
grok --plugin-dir "/path/to/ecc-plugin"

# or copy the checkout into the user plugin directory
mkdir -p ~/.grok/plugins
cp -R "/path/to/ecc-plugin" ~/.grok/plugins/ecc-custom
```

Start a session with `/ecc-operating-charter`. Depending on the surface, plugin skills may also appear with the `ecc-custom:` prefix.

To import this repository as a Grok Build marketplace, use [`.cursor-plugin/marketplace.json`](.cursor-plugin/marketplace.json) (`ecc-custom`).

### First session on any host

1. Load the operating charter (`ecc-operating-charter`).
2. Right-size the request: T1 hotfix, T2 story, T3 epic, or T4 incident.
3. Load only the matching `rules/*.mdc` files for the work in front of you. Load `HOW-WE-WORK.md` for T3, conflict, or onboarding.
4. Dispatch the owning `ecc-*` role. Keep Maker ≠ Checker.
5. Pause for explicit approval before installing skills, pushing to `main`, destructive database work, auth/secret changes, or live production mutations.

### Installing upstream `affaan-m/ECC` alongside `ecc-custom`

```bash
npm i -g ecc-universal
```

This installs the `ecc`, `ecc-universal`, `ecc-install`, `ecc-memory-mcp`, `ecc-plan-canvas`, and `ecc-control-pane` CLIs globally without colliding with `ecc-custom`.

---

## Installation for AI agents

Use this section when the user asks you to install, load, enable, or set up `ecc-custom`. Follow it in order. Do not invent a different installer, package name, or destination folder.

### 1. Confirm approval and host

1. Installing a plugin is a human approval gate. Proceed only if the user explicitly asked to install or load this plugin.
2. Identify the host: **Antigravity**, **Claude Code**, or **Grok Build**. If the host is unclear, ask once.
3. Keep the plugin `name` as `ecc-custom` and the install folder name as `ecc-custom` so it can sit beside upstream `ecc`.
4. Use only the canonical repository: `https://github.com/khoantd/ecc-plugin`.

### 2. Install only plugin files

Ship or copy these paths:

- `plugin.json`
- `.claude-plugin/`
- `.cursor-plugin/`
- `skills/`
- `agents/`
- `rules/`
- `HOW-WE-WORK.md`
- `README.md`
- `LICENSE`
- `scripts/validate-plugin.py`

Do **not** copy local workspace scaffolding into the install destination: `.cursor/`, `.claude/`, `.kiro/`, `.agents/`, root `AGENTS.md`, `GEMINI.md`, or `tasks/`. Workspace `.claude/` is not the Claude plugin manifest. The Claude plugin manifest is `.claude-plugin/plugin.json`.

### 3. Install for the detected host

**Antigravity**

```bash
git clone https://github.com/khoantd/ecc-plugin.git ~/.gemini/config/plugins/ecc-custom
```

Windows (PowerShell):

```powershell
git clone https://github.com/khoantd/ecc-plugin.git "$env:USERPROFILE\.gemini\config\plugins\ecc-custom"
```

**Claude Code** — one session from a local checkout:

```bash
claude --plugin-dir "/path/to/ecc-plugin"
```

**Claude Code** — marketplace install:

```bash
claude plugin marketplace add khoantd/ecc-plugin
claude plugin install ecc-custom@ecc-custom
```

**Grok Build Agents Window** — copy the checkout to `~/.cursor/plugins/local/ecc-custom`. Do not use a symlink that resolves outside that folder. Ask the user to reload the Agents Window, then confirm skills, agents, and rules in Customize.

**Grok Build Terminal UI** — one session:

```bash
grok --plugin-dir "/path/to/ecc-plugin"
```

**Grok Build Terminal UI** — persistent copy:

```bash
mkdir -p ~/.grok/plugins
cp -R "/path/to/ecc-plugin" ~/.grok/plugins/ecc-custom
```

### 4. Verify the install

From the plugin root:

```bash
python3 scripts/validate-plugin.py
```

On Claude Code, also run:

```bash
claude plugin validate .
```

Confirm these exist after install: `plugin.json`, `skills/ecc-operating-charter/SKILL.md`, `agents/ecc-po.md`, and `rules/ecc-operating-charter.mdc`.

### 5. First session after install

1. Load skill `ecc-operating-charter` (Claude Code: `/ecc-custom:ecc-operating-charter`).
2. Right-size the user's request: T1 hotfix, T2 story, T3 epic, or T4 incident.
3. Load only the matching `rules/*.mdc` files for the work in front of you. Load `HOW-WE-WORK.md` for T3, conflict, or onboarding.
4. Dispatch the owning `ecc-*` role. Developers never self-approve.
5. Ask before installing companion skills (Stitch, Taste, Emil, find-skills), pushing to `main`, destructive database work, auth/secret changes, or live production mutations.

### 6. Stop conditions

Stop and ask the user if:

- the destination folder already contains a different `ecc-custom` checkout
- the host is unknown
- install would overwrite unrelated plugins
- companion plugins are required for the requested design pipeline and are not installed

Do not rename this plugin to `ecc`. Do not install it into a folder named `ecc`.

---

## The 9-role SDLC team (`agents/`)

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

## 5-gate Maker-Checker sign-off chain

1. **Gate 1 · Automated Guardrails** (`ecc-devops` / CI) — `typecheck`, tests, SAST/lint, `<800` lines/file, zero `as any` / `console.log` / boundary leaks.
2. **Gate 2 · Code & Design Conformance** (`ecc-solution-designer`) — coding format + exact match to ADRs, contracts, schema, threats & `DESIGN.md`.
3. **Gate 3 · Requirement, QA & Security** (`ecc-qe`) — FR→code→test RTM, OWASP/auth/PII review, click-path & worst-case UI audits.
4. **Gate 4 · Business UAT Sign-Off** (`ecc-po` + `ecc-ba` on T3) — verifies live behavior meets Sprint Goal, ACs & non-goals.
5. **Gate 5 · Release & Final Sign-Off** (`ecc-devops` → **User**) — confirms Gates 1–4 green, docs/runbook updated, rollback ready → explicit human approval to ship.

---

## Related companion plugins and skills

This repository stays focused on the ECC plugin itself. Install companions with the host plugin manager, `/find-skills`, or:

```bash
npx skills find <topic>
npx skills add <owner/repo>
```

| Companion | Skills / Components | Role in ECC |
| :--- | :--- | :--- |
| **Stitch** (`stitch` plugin + `stitch` CLI skill) | `explore-designs`, `edit-design`, `code-to-design`, `design-md`, `design-to-code` | Visual mockups, multi-option canvas & `DESIGN.md` extraction |
| **Taste** (`taste-skill`) | `design-taste-frontend`, `taste-copywriting` | Aesthetic craft, layout, anti-slop & UX copy |
| **Emil** (`emil`) | `emil-design-eng`, `choreograph`, `gestures`, `mobile-native`, `break-ui`, `fix-layout-shift`, `ui-research` | Motion, haptics, mobile ergonomics & CLS/worst-case UI audits |
| **Find Skills** (`find-skills`) | `find-skills` | Dynamic vertical & domain skill discovery (Phase 0A `ecc-biz-stakeholder`) |
| **GitHub** (`github`) | `github` (`gh` CLI & API workflows) | PRs, Actions CI/SAST debugging & Git Data API workflows (`ecc-devops`) |
| *(Optional)* **Mobbin** (`mobbin`) | `search`, `redesign-screen`, `best-practices` | Real-app UI reference patterns & redesign inspiration |
| *(Optional)* **Graphify** (`graphify`) | `graphify` | Knowledge-graph indexing across codebases & documentation |

---

## License

This plugin is released under the [MIT License](LICENSE). It is a custom fork of [`affaan-m/ecc`](https://github.com/affaan-m/ecc), which is also MIT-licensed. Keep the upstream copyright notice when you redistribute.

Validate packaging with:

```bash
python3 scripts/validate-plugin.py
claude plugin validate .
```

## Attribution

Based on [`affaan-m/ecc`](https://github.com/affaan-m/ecc) by Affaan Mustafa. Host manifests: [`plugin.json`](plugin.json), [`.claude-plugin/plugin.json`](.claude-plugin/plugin.json), [`.cursor-plugin/plugin.json`](.cursor-plugin/plugin.json). Canonical repository: [`khoantd/ecc-plugin`](https://github.com/khoantd/ecc-plugin).
