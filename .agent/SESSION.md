# Agent session

> Cross-tool handoff state for Cursor, Claude Code, and Kiro. Update at session end (`/handoff`) or phase changes; read at session start (`/resume`).

## Meta

| Field | Value |
|-------|-------|
| **Updated** | 2026-12-31 |
| **Phase** | review |
| **Tool** | cursor |
| **Persona** | _(none)_ |

## Goal

Add first-class Claude Code and Grok Build support to the `ecc-custom` plugin while keeping the Antigravity layout working.

## Done

- Mapped the repository (onboarding complete)
- Added `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`
- Added `.cursor-plugin/plugin.json` and `.cursor-plugin/marketplace.json`
- Added `skills/ecc-operating-charter/SKILL.md` and `rules/ecc-operating-charter.mdc`
- Documented host install in `README.md` and host dispatch in `HOW-WE-WORK.md`
- Added host model mapping on all 9 role agents
- `claude plugin validate .` passed (exit 0); `--strict` also passed
- README rewritten for Antigravity, Claude Code, and Grok Build using `khoantd/ecc-plugin` install URLs

## In progress

- _(none)_
- **Blockers:** none

## Next

1. User installs/loads the plugin in Claude Code (`claude --plugin-dir`) and Grok Build (`grok --plugin-dir` or copy to plugin dirs)
2. Optional: add LICENSE/icon only if submitting to official directories
3. Commit when the user asks

## Decisions

- Keep plugin name `ecc-custom` and reuse existing `skills/` + `agents/` rather than copying trees into `.claude/skills/`
- Claude always-on instructions ship as a skill because plugin-root `CLAUDE.md` is not loaded
- Grok Agents Window needs `.cursor-plugin/plugin.json` to load rules and agents; root `plugin.json` covers Agent Plugins skills
- Did not invent a LICENSE; directory submission is out of scope

## Gotchas

- Clone/install folder name should stay `ecc-custom`
- Grok Agents Window skips local-plugin symlinks that resolve outside `~/.cursor/plugins/local`
- Workspace `.claude/` is untracked scaffolding, not the Claude plugin manifest
- Local git remote is `khoantd/ecc-plugin`; README/manifests still use `noahpetshop89-dev/ecc-plugin`

## Pointers

| Item | Location |
|------|----------|
| Spec | `SPEC.md` |
| Tasks | `tasks/todo.md` |
| Branch | `main` |
| Key files | `.claude-plugin/`, `.cursor-plugin/`, `skills/ecc-operating-charter/`, `README.md`, `HOW-WE-WORK.md` |
