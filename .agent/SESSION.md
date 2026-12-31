# Agent session

> Cross-tool handoff state for Cursor, Claude Code, and Kiro. Update at session end (`/handoff`) or phase changes; read at session start (`/resume`).

## Meta

| Field | Value |
|-------|-------|
| **Updated** | 2026-12-31 |
| **Phase** | build |
| **Tool** | cursor |
| **Persona** | _(none)_ |

## Goal

Add first-class Claude Code and Grok Build support to the `ecc-custom` plugin while keeping the Antigravity layout working. Current work: implement the P0 best-practice fixes.

## Done

- Mapped the repository (onboarding complete)
- Added Claude Code and Grok Build host manifests and operating charter
- README documents Antigravity, Claude Code, and Grok Build install
- Best-practice review delivered
- Canonicalized repo URLs to `khoantd/ecc-plugin`
- Added MIT `LICENSE` (upstream Affaan Mustafa + ecc-custom contributors) and `license: MIT` on host manifests
- Gitignored and untracked class-ai-agent scaffolding; local copies remain on disk
- Fixed dangling refs, mojibake, and stray YAML in `rules/AGENTS.md`
- Added `scripts/validate-plugin.py`; validator PASS; `claude plugin validate .` and `--strict` passed

## In progress

- _(none)_
- **Blockers:** none

## Next

1. User reviews the P0 changes and asks to commit if they want them saved
2. Optional P1: shorten always-apply rules, align skill names, plugin-relative impeccable paths
3. User installs/loads the plugin in Claude Code and Grok Build
4. Optional icon only if submitting to official directories

## Decisions

- Canonical GitHub owner is `khoantd`, matching this checkout's `origin` and README install URLs
- LICENSE is MIT because upstream `affaan-m/ECC` is MIT; copyright keeps Affaan Mustafa and adds ecc-custom contributors
- Scaffolding remains locally for Cursor/Claude/Kiro work in this workspace, but is no longer part of the plugin git tree
- `.agent/SESSION.md` and `.agent/PROJECT.md` stay tracked for maintainer continuity
- Did not commit; user did not ask

## Gotchas

- Clone/install folder name should stay `ecc-custom`
- Grok Agents Window skips local-plugin symlinks that resolve outside `~/.cursor/plugins/local`
- Workspace `.claude/` is scaffolding, not the Claude plugin manifest
- `git rm --cached` staged scaffolding deletions; files still exist locally
- `claude plugin validate .` warns that no icon is present
- `tasks/` is gitignored; local `tasks/todo.md` is still used for this workspace

## Pointers

| Item | Location |
|------|----------|
| Spec | `SPEC.md` |
| Tasks | `tasks/todo.md` (local, gitignored) |
| Branch | `main` |
| Key files | `LICENSE`, `scripts/validate-plugin.py`, `.claude-plugin/`, `.cursor-plugin/`, `rules/AGENTS.md`, `README.md` |
| Review canvas | `/Users/macbook/.cursor/projects/Volumes-Data-Software-Development-TypeScript-ecc-plugin/canvases/ecc-plugin-best-practices-review.canvas.tsx` |
