---
name: agent-continuity
description: Hand off and resume work through .agent/SESSION.md across Cursor, Claude Code, Grok Build, and Kiro.
---

# Agent Continuity Skill

## Purpose

Keep **Cursor**, **Claude Code**, **Grok Build**, **Antigravity**, and **Kiro** aligned on in-flight work using **`.agent/SESSION.md`** in the project under development.

Workspace overlays such as `.cursor/commands/`, `.claude/commands/`, or Kiro steering files are optional. Plugin users who only installed `ecc-custom` still use this skill: create `.agent/SESSION.md` if it is missing, then resume and hand off from that file.

This skill applies to every ECC role agent in `agents/ecc-*.md`.

---

## When to apply

| Situation | Action |
|-----------|--------|
| First session on a project and `.agent/PROJECT.md` is missing | Map the repo into `.agent/PROJECT.md`, then continue the user request |
| New chat, same feature | Resume — read SESSION first |
| End of session | Handoff — update SESSION |
| Switch IDE or host | Handoff, then Resume on the next host |
| Switch ECC role | Update Meta `persona`; leave handoff notes for the next role |
| Phase change | Update Meta `phase` |

---

## SESSION schema

```markdown
# Agent session

## Meta
Updated, Phase (spec|plan|build|test|review|debug), Tool, optional Persona

## Goal
## Done
## In progress
## Next
## Decisions
## Gotchas
## Pointers
```

Never store secrets, tokens, or PII in SESSION. Use issue links, commit SHAs, and file paths.

---

## Handoff checklist

- [ ] Meta: date, phase, tool, persona
- [ ] Goal still accurate
- [ ] Done / In progress / Next are current
- [ ] Decisions and gotchas captured
- [ ] Pointers list spec, branch, and key files
- [ ] No secrets or PII

---

## Resume checklist

- [ ] Read `.agent/PROJECT.md` if present
- [ ] Read `.agent/SESSION.md`
- [ ] Read the linked spec or task list if present
- [ ] Confirm git status matches SESSION
- [ ] Continue the first Next item

If `.agent/SESSION.md` is missing, survey the repo, write the file, and continue.
