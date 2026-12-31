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

Add first-class Claude Code and Grok Build support to the `ecc-custom` plugin while keeping the Antigravity layout working. Current work: P1 host-quality fixes from the best-practice review.

## Done

- Mapped the repository (onboarding complete)
- Added Claude Code and Grok Build host manifests and operating charter
- README documents Antigravity, Claude Code, and Grok Build install
- Best-practice review delivered
- Canonicalized repo URLs to `khoantd/ecc-plugin`
- Added MIT `LICENSE` and `license: MIT` on host manifests
- Gitignored and untracked class-ai-agent scaffolding
- Fixed dangling refs, mojibake, and stray YAML in `rules/AGENTS.md`
- Added `scripts/validate-plugin.py`; validator PASS; `claude plugin validate .` and `--strict` passed
- P1 F5: `ecc-operating-charter.mdc` is the only always-apply rule; engineering rules split into glob-scoped `.mdc` files; `rules/AGENTS.md` is a short index
- P1 F6: skill `name` matches folder slug and kebab-case
- P1 F7: impeccable commands resolve from the skill folder / plugin root
- P1 F8: skill descriptions capped at 300 characters; skills over 500 lines moved examples into `references/`
- P1 F9: dangling skill cross-links retargeted to skills this plugin ships
- P1 F10: role agents declare `model: inherit` and `readonly`
- P1 F11: manuals inventory 80 SDLC skills + charter + optional companions
- P1 F12: `agent-continuity` is plugin-portable and lists Grok Build
- P1 F13: marketplace owner URL aligned; icon still omitted
- README now has an **Installation for AI agents** section with host-specific steps, verification, and stop conditions

## In progress

- _(none)_
- **Blockers:** none

## Next

1. User reviews the P1 changes and the AI-agent install section, then asks to commit if they want them saved
2. Optional P2: CI for manifests/frontmatter/links, CHANGELOG, T3 right-sizing, companion fallback
3. User installs/loads the plugin in Claude Code and Grok Build
4. Optional icon only if submitting to official directories

## Decisions

- Canonical GitHub owner is `khoantd`
- LICENSE is MIT
- Scaffolding stays local and gitignored
- Only `ecc-operating-charter.mdc` is always-apply; TypeScript/security rules are glob-scoped
- `HOW-WE-WORK.md` loads for T3, conflict, ceremonies, or onboarding
- `find-skills` is documented as an optional companion
- Did not add a plugin icon
- Did not commit; user did not ask

## Gotchas

- Clone/install folder name should stay `ecc-custom`
- Grok Agents Window skips local-plugin symlinks that resolve outside `~/.cursor/plugins/local`
- Workspace `.claude/` is scaffolding, not the Claude plugin manifest
- `claude plugin validate .` warns that no icon is present
- `tasks/` is gitignored; local `tasks/todo.md` is still used for this workspace
- Impeccable vendor files keep original CRLF line endings
- `ecc-biz-stakeholder` is `readonly: true`; other roles write docs, tests, or code

## Pointers

| Item | Location |
|------|----------|
| Spec | `SPEC.md` |
| Tasks | `tasks/todo.md` (local, gitignored) |
| Branch | `main` |
| Key files | `rules/`, `scripts/validate-plugin.py`, `skills/*/SKILL.md`, `agents/ecc-*.md`, `HOW-WE-WORK.md`, `README.md` |
| Review canvas | `/Users/macbook/.cursor/projects/Volumes-Data-Software-Development-TypeScript-ecc-plugin/canvases/ecc-plugin-best-practices-review.canvas.tsx` |
