---
name: retro
description: "Facilitate sprint retrospectives, identify recurring patterns, sentiment trends, and track action items with owners and due dates. Use at the end of a sprint, wave, or milestone."
---

# Sprint Retrospective (`retro`)

Analyze retrospective data for recurring themes, delivery friction, sentiment trends, and action item effectiveness across the ECC team.

## Input Format

```json
{
  "sprint_name": "Wave 6",
  "went_well": ["Zero regressions on core P&L", "Caught auth bypass in ceremony review"],
  "improvements": ["Add CI workflow", "Close API route test coverage gap"],
  "action_items": [
    {"description": "Ship Slice 6A HMAC session fix", "owner": "BE", "status": "done"},
    {"description": "Add .github/workflows/ci.yml", "owner": "DevOps", "status": "pending"}
  ],
  "participants": 9
}
```

## Workflow

1. **Gather Facts First:** Pull concrete metrics (tests passing, bugs caught, DORA/lead time, completed backlog items, blockers).
2. **Cluster Themes:** Group observations into *Keep Doing*, *Start Doing*, *Stop Doing*, and *Risks / Systemic Friction*.
3. **Audit Previous Actions:** Mark prior retro actions `done`, `in_progress`, or `carried_over` (flag items carried over ≥2 sprints for EM escalation).
4. **Commit Few, High-Leverage Actions:** Limit to **1–3 concrete actions**, each with **one named owner**, **track (`T1`/`T2`)**, and **measurable done criteria**.
