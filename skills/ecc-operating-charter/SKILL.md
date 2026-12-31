---
name: ecc-operating-charter
description: Load the ECC 9-role SDLC operating charter, tracks, and 5-gate Maker-Checker sign-off. Use at session start, when sizing T1–T4 work, dispatching ecc-* roles, or resolving skill overlap.
---

# ECC Operating Charter

This skill is the host-portable entry point for the ECC Custom harness. Claude Code does not load a plugin-root `CLAUDE.md`; Grok Build and Antigravity load plugin rules separately. Read the source files below from the plugin root (the directory that contains `plugin.json`, `skills/`, `agents/`, and `rules/`).

## Load these files

1. [`rules/ecc-operating-charter.mdc`](../../rules/ecc-operating-charter.mdc) — always-on charter
2. Matching files under [`rules/`](../../rules/) for the work in front of you (security, TypeScript, testing, SDLC routing, design orchestration)
3. [`HOW-WE-WORK.md`](../../HOW-WE-WORK.md) — only for T3 epics, role conflict, ceremonies, or onboarding
4. Matching role file in [`agents/`](../../agents/) when a phase owner is required

[`rules/AGENTS.md`](../../rules/AGENTS.md) is the short index of those rule files.

## How to run work

1. Right-size the request: T1 hotfix, T2 story, T3 epic, T4 incident.
2. Keep one owning role per phase. Developers never self-approve (`Maker ≠ Checker`).
3. Dispatch role agents from `agents/ecc-*.md`. On Claude Code they appear as `ecc-custom:ecc-po`, `ecc-custom:ecc-be-dev`, and so on.
4. Invoke skills from `skills/<name>/SKILL.md`. On Claude Code they appear as `/ecc-custom:<skill-name>`.
5. Map model tiers to the current host:
   - **Antigravity:** Gemini Neon (High) for define/audit; Gemini Helium (High) for frozen-spec execution
   - **Claude Code:** flagship reasoning model for Neon work; default/fast model for Helium work
   - **Grok Build:** highest available reasoning model for Neon work; default Grok model for Helium work
6. Stop at human approval gates before installing skills, pushing to `main`, destructive DB changes, auth/secret changes, or live production mutations.

## Do not

- Skip a required gate for the chosen track
- Run overlapping sibling skills for the same job (see `HOW-WE-WORK.md` §6A)
- Treat Antigravity-only dispatch APIs as required on Claude Code or Grok Build; use the host subagent mechanism with the same role files
