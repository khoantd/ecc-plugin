# ECC Core Engineering Rules

Always-apply host rule: [`ecc-operating-charter.mdc`](ecc-operating-charter.mdc).
Load the matching rule file for the work in front of you. Do not load every file on every turn.

| File | When to load |
| :--- | :--- |
| [`ecc-operating-charter.mdc`](ecc-operating-charter.mdc) | Every session: tracks, Maker-Checker, approval gates |
| [`ecc-security.mdc`](ecc-security.mdc) | Auth, secrets, user input, APIs, or any commit |
| [`ecc-coding-style.mdc`](ecc-coding-style.mdc) | Writing or reviewing application code |
| [`ecc-testing.mdc`](ecc-testing.mdc) | Tests, TDD, coverage |
| [`ecc-typescript.mdc`](ecc-typescript.mdc) | TypeScript or JavaScript source |
| [`ecc-typescript-security.mdc`](ecc-typescript-security.mdc) | TS/JS secrets and security review |
| [`ecc-sdlc-routing.mdc`](ecc-sdlc-routing.mdc) | Role dispatch or skill overlap |
| [`ecc-design-orchestration.mdc`](ecc-design-orchestration.mdc) | UI/UX design or frontend skill routing |

Load [`HOW-WE-WORK.md`](../HOW-WE-WORK.md) for T3 epics, role conflict, ceremonies, or onboarding.

## Security response

If a security issue is found: stop, use **ecc-qe** with **security-review**, fix CRITICAL issues, rotate exposed secrets.

## Testing

Use **tdd-workflow** for new features and bug fixes. Target 80% coverage.

## How we work (always-on summary)

1. Right-size: T1 hotfix, T2 story, T3 epic, T4 incident.
2. One owning role per phase. Developers never self-approve.
3. Pause for user approval before installing skills, pushing to `main`, destructive DB work, auth/secret changes, or live production mutations.
4. Session entry: skill `ecc-operating-charter`. Continuity: `agent-continuity` and `.agent/SESSION.md`.
