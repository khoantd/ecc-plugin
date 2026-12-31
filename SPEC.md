# Feature: Claude Code and Grok Build plugin support

## Objective

Make `ecc-custom` installable and usable as a first-class plugin in Claude Code and Grok Build, while keeping the existing Antigravity layout (`plugin.json`, `skills/`, `agents/`, `rules/`).

## Target Users

Developers who run this ECC harness in Claude Code or Grok Build (Agents Window or Terminal UI), not only Antigravity.

## Core Features

1. **Claude Code plugin** — `.claude-plugin/plugin.json` plus marketplace catalog so `/plugin marketplace add` and `--plugin-dir` load the 80 SDLC skills and 9 role agents.
2. **Grok Build plugin** — root `plugin.json` remains the Agent Plugins manifest; `.cursor-plugin/plugin.json` exposes rules, agents, and skills on the Agents Window.
3. **Always-on operating charter** — Claude Code does not load plugin-root `CLAUDE.md`, so the charter ships as a skill and a Grok `.mdc` rule that point at `HOW-WE-WORK.md` and `rules/AGENTS.md`.
4. **Host-aware routing** — Gemini Neon/Helium tiers map to the host flagship and default models on Claude Code and Grok Build.

## Out of Scope

- Rewriting the 80 skill bodies
- Publishing to official Anthropic or Grok marketplaces
- Changing Antigravity install path or plugin `name` (`ecc-custom`)
- Copying all skills into `.claude/skills/` or `.grok/skills/`

## Technical Constraints

- Keep plugin `name` as `ecc-custom` so it can coexist with upstream `ecc`
- Do not put `CLAUDE.md` at the plugin root (Claude Code ignores it and `claude plugin validate` warns)
- Do not list `agents/` as a Claude manifest directory path that replaces default scan with a directory (Claude `agents` paths are files)
- Preserve existing Antigravity files and behavior

## Acceptance Criteria

- [x] `claude plugin validate .` passes for the plugin directory
- [x] Claude marketplace catalog lists `ecc-custom` with source `.`
- [x] Grok Build manifest exists at `.cursor-plugin/plugin.json`
- [x] Skills and agents remain in `skills/` and `agents/`
- [x] README documents Claude Code and Grok Build install/load commands
- [x] Operating charter is loadable without Antigravity-only files
