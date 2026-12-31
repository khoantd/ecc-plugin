# Project structure map

> Persistent overview for AI agents. Generated on first run by `/understand` (see `.cursor/commands/understand-project.md`). Update when architecture changes significantly.

## Meta

| Field | Value |
|-------|-------|
| **Updated** | 2026-12-31 |
| **Tool** | cursor |

## Stack

- **Product:** Multi-host plugin `ecc-custom` (`plugin.json` v1.0.0) — customized 9-role Agile/Scrum engineering harness based on [`affaan-m/ECC`](https://github.com/affaan-m/ECC).
- **Hosts:** Antigravity (`plugin.json`), Claude Code (`.claude-plugin/`), Grok Build (`.cursor-plugin/` + Agent Plugins root manifest).
- **Content:** Markdown skills (`skills/*/SKILL.md`), role subagents (`agents/ecc-*.md`), operating rules (`HOW-WE-WORK.md`, `rules/AGENTS.md`, `rules/ecc-operating-charter.mdc`).
- **Executable code in-plugin:** `skills/impeccable/scripts/` (live browser UI helpers), `skills/systematic-debugging/find-polluter.sh`.
- **Runtime target:** TypeScript / React / Next.js / PostgreSQL / Playwright / k6 (encoded as skill guidance, not as app source).
- **Workspace overlays (gitignored, local only):** `class-ai-agent` scaffolding — `.cursor/`, `.claude/`, `.kiro/`, `.agents/`, `.agent/rules/`, `AGENTS.md`, `GEMINI.md`, `tasks/`.
- **No** root `package.json`, lockfile, or `.env.example`. This repo is a plugin distribution, not a runnable application.
- **License:** MIT (`LICENSE`), retaining upstream ECC copyright.

## Layout

| Path | Purpose |
|------|---------|
| `plugin.json` | Antigravity / Agent Plugins metadata (`name`: `ecc-custom`) |
| `.claude-plugin/` | Claude Code plugin + marketplace manifests |
| `.cursor-plugin/` | Grok Build plugin + marketplace manifests |
| `README.md` | Install for Antigravity, Claude Code, and Grok Build |
| `HOW-WE-WORK.md` | Full operating manual: RACI, T1–T4 tracks, overlap matrix, ceremonies, model tiers |
| `rules/` | Always-apply charter (`.mdc`), glob-scoped engineering rules, and `AGENTS.md` index |
| `agents/` | Nine SDLC role subagents (`ecc-*.md`) |
| `skills/` | 80 SDLC skills plus `ecc-operating-charter` |
| `.cursor/` `.claude/` `.kiro/` `.agents/` | Multi-IDE agent scaffolding (Cursor is canonical; sync with `npm run sync:all` if a manifest exists) |
| `.agent/` | Continuity: `SESSION.md`, `PROJECT.md`, Antigravity supplement rules |
| `tasks/` | Sprint checklist (`todo.md`) |
| `.codegraph/` | Local CodeGraph index (gitignored) |

## Entry points

- Plugin identity: `plugin.json`, `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json`
- Human + agent source of truth: `HOW-WE-WORK.md` and `rules/AGENTS.md`
- Host session entry: `skills/ecc-operating-charter/SKILL.md`
- Role dispatch: `agents/ecc-biz-stakeholder.md` (0A) through `agents/ecc-devops.md` (5) plus `agents/ecc-em.md`
- Skill activation: `skills/<name>/SKILL.md`

## Key files

- `plugin.json`
- `.claude-plugin/plugin.json`
- `.cursor-plugin/plugin.json`
- `README.md`
- `HOW-WE-WORK.md`
- `rules/AGENTS.md`
- `rules/ecc-operating-charter.mdc`
- `rules/ecc-*.mdc`
- `agents/ecc-*.md`
- `skills/ecc-operating-charter/SKILL.md`
- `skills/verification-loop/SKILL.md`
- `.agent/SESSION.md`
- `tasks/todo.md`

## Commands

| Action | Command |
|--------|---------|
| Install (Antigravity) | Clone into `~/.gemini/config/plugins/ecc-custom` |
| Load (Claude Code, one session) | `claude --plugin-dir "<repo>"` |
| Install (Claude Code marketplace) | `claude plugin marketplace add khoantd/ecc-plugin` then `claude plugin install ecc-custom@ecc-custom` |
| Validate (packaging) | `python3 scripts/validate-plugin.py` |
| Validate (Claude Code) | `claude plugin validate .` |
| Load (Grok Build TUI) | `grok --plugin-dir "<repo>"` |
| Local Grok Agents Window test | Copy repo to `~/.cursor/plugins/local/ecc-custom` |
| Upstream ECC | `npm i -g ecc-universal` |
| App install/dev/test/build | None at repo root — no Node app scripts |

## Code intelligence

| Item | Status |
|------|--------|
| CodeGraph index | `.codegraph/` present — 77 files, 3113 nodes, 8504 edges (mostly skill scripts + scaffolding Python/JS; markdown skills are not indexed as symbols) |
| Workspace root | `/Volumes/Data/Software Development/TypeScript/ecc-plugin` |
| OntoSight | Optional — `npx royalsolution-ontosight@0.2.1 "/Volumes/Data/Software Development/TypeScript/ecc-plugin"` |

## Notes

- Install as folder `ecc-custom` so it can sit beside upstream `affaan-m/ECC` (`name: "ecc"`).
- Process model: one owning role per phase; Maker ≠ Checker; T1 hotfix through T4 incident tracks; 5-gate sign-off.
- Canonical GitHub repo is `https://github.com/khoantd/ecc-plugin`. Manifests, marketplace catalogs, and README install commands use that owner.
- Local class-ai-agent scaffolding stays on disk for this workspace and is gitignored so plugin clones do not receive it. Do not confuse workspace `.claude/` scaffolding with `.claude-plugin/` host support.
- Claude Code does not load plugin-root `CLAUDE.md`; use `ecc-operating-charter`.
- `python3 scripts/validate-plugin.py` and `claude plugin validate .` pass. Directory submission still wants an icon; that remains optional.
