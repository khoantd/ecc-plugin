# ECC Core Engineering Rules (TypeScript / Web)


---
# Security Guidelines

## Mandatory Security Checks

Before ANY commit:
- [ ] No hardcoded secrets (API keys, passwords, tokens)
- [ ] All user inputs validated
- [ ] SQL injection prevention (parameterized queries)
- [ ] XSS prevention (sanitized HTML)
- [ ] CSRF protection enabled
- [ ] Authentication/authorization verified
- [ ] Rate limiting on all endpoints
- [ ] Error messages don't leak sensitive data

## Secret Management

- NEVER hardcode secrets in source code
- ALWAYS use environment variables or a secret manager
- Validate that required secrets are present at startup
- Rotate any secrets that may have been exposed

## Security Response Protocol

If security issue found:
1. STOP immediately
2. Use **security-reviewer** agent
3. Fix CRITICAL issues before continuing
4. Rotate any exposed secrets
5. Review entire codebase for similar issues

---
# Coding Style

## Immutability (CRITICAL)

ALWAYS create new objects, NEVER mutate existing ones:

```
// Pseudocode
WRONG:  modify(original, field, value) â†’ changes original in-place
CORRECT: update(original, field, value) â†’ returns new copy with change
```

Rationale: Immutable data prevents hidden side effects, makes debugging easier, and enables safe concurrency.

## Core Principles

### KISS (Keep It Simple)

- Prefer the simplest solution that actually works
- Avoid premature optimization
- Optimize for clarity over cleverness

### DRY (Don't Repeat Yourself)

- Extract repeated logic into shared functions or utilities
- Avoid copy-paste implementation drift
- Introduce abstractions when repetition is real, not speculative

### YAGNI (You Aren't Gonna Need It)

- Do not build features or abstractions before they are needed
- Avoid speculative generality
- Start simple, then refactor when the pressure is real
- No speculative abstraction before the second caller: no interface extracted
  from a single implementation, no factory for one product, no config option
  for a value that never varies. A deliberate boundary is not speculative: a
  repository interface that isolates business logic from storage (see
  `patterns.md`) earns its place at the first implementation

## File Organization

MANY SMALL FILES > FEW LARGE FILES:
- High cohesion, low coupling
- 200-400 lines typical, with 800 lines as a soft maintainability ceiling for source files
- Test, generated, and vendored files may exceed the ceiling when their size is justified by their role
- Extract utilities from large modules
- Organize by feature/domain, not by type

## Error Handling

ALWAYS handle errors comprehensively:
- Handle errors explicitly at every level
- Provide user-friendly error messages in UI-facing code
- Log detailed error context on the server side
- Never silently swallow errors

## Input Validation

ALWAYS validate at system boundaries:
- Validate all user input before processing
- Use schema-based validation where available
- Fail fast with clear error messages
- Never trust external data (API responses, user input, file content)

## Naming Conventions

> **Language note**: This rule may be overridden by language-specific rules for
> languages where a pattern is not idiomatic. Casing and framework-specific
> prefixes belong to the applicable language or package rule.

Language-independent:

- Descriptive names: the name says what the thing holds or does, without a comment.
- Boolean names read clearly as claims under the applicable language or package
  convention.
- Where the language draws the distinction, constants and types are visually
  distinct from ordinary values in the form its language or package rule defines.

## Code Smells to Avoid

### Deep Nesting

Prefer early returns over nested conditionals once the logic starts stacking.

### Magic Numbers

Use named constants for meaningful thresholds, delays, and limits.

### Long Functions

Split large functions into focused pieces with clear responsibilities.

## Code Quality Checklist

Before marking work complete:
- [ ] Code is readable and well-named
- [ ] Functions are small (<50 lines)
- [ ] Files are focused (<800 lines)
- [ ] No deep nesting (>4 levels)
- [ ] Proper error handling
- [ ] No hardcoded values (use constants or config)
- [ ] No mutation (immutable patterns used)

---
# Testing Requirements

## Minimum Test Coverage: 80%

Test Types (ALL required):
1. **Unit Tests** - Individual functions, utilities, components
2. **Integration Tests** - API endpoints, database operations
3. **E2E Tests** - Critical user flows (framework chosen per language)

## Test-Driven Development

MANDATORY workflow:
1. Write test first (RED)
2. Run test - it should FAIL
3. Write minimal implementation (GREEN)
4. Run test - it should PASS
5. Refactor (IMPROVE)
6. Verify coverage (80%+)

## Troubleshooting Test Failures

1. Use **tdd-guide** agent
2. Check test isolation
3. Verify mocks are correct
4. Fix implementation, not tests (unless tests are wrong)

## Agent Support

- **tdd-guide** - Use PROACTIVELY for new features, enforces write-tests-first

## Test Structure (AAA Pattern)

Prefer Arrange-Act-Assert structure for tests:

```typescript
test('calculates similarity correctly', () => {
  // Arrange
  const vector1 = [1, 0, 0]
  const vector2 = [0, 1, 0]

  // Act
  const similarity = calculateCosineSimilarity(vector1, vector2)

  // Assert
  expect(similarity).toBe(0)
})
```

### Test Naming

Use descriptive names that explain the behavior under test:

```typescript
test('returns empty array when no markets match query', () => {})
test('throws error when API key is missing', () => {})
test('falls back to substring search when Redis is unavailable', () => {})
```

---
---
paths:
  - "**/*.ts"
  - "**/*.tsx"
  - "**/*.js"
  - "**/*.jsx"
---
# TypeScript/JavaScript Coding Style

> This file extends [common/coding-style.md](../common/coding-style.md) with TypeScript/JavaScript specific content.

## Types and Interfaces

Use types to make public APIs, shared models, and component props explicit, readable, and reusable.

### Public APIs

- Add parameter and return types to exported functions, shared utilities, and public class methods
- Let TypeScript infer obvious local variable types
- Extract repeated inline object shapes into named types or interfaces

```typescript
// WRONG: Exported function without explicit types
export function formatUser(user) {
  return `${user.firstName} ${user.lastName}`
}

// CORRECT: Explicit types on public APIs
interface User {
  firstName: string
  lastName: string
}

export function formatUser(user: User): string {
  return `${user.firstName} ${user.lastName}`
}
```

### Interfaces vs. Type Aliases

- Use `interface` for object shapes that may be extended or implemented
- Use `type` for unions, intersections, tuples, mapped types, and utility types
- Prefer string literal unions over `enum` unless an `enum` is required for interoperability

```typescript
interface User {
  id: string
  email: string
}

type UserRole = 'admin' | 'member'
type UserWithRole = User & {
  role: UserRole
}
```

### Avoid `any`

- Avoid `any` in application code
- Use `unknown` for external or untrusted input, then narrow it safely
- Use generics when a value's type depends on the caller

```typescript
// WRONG: any removes type safety
function getErrorMessage(error: any) {
  return error.message
}

// CORRECT: unknown forces safe narrowing
function getErrorMessage(error: unknown): string {
  if (error instanceof Error) {
    return error.message
  }

  return 'Unexpected error'
}
```

### React Props

- Define component props with a named `interface` or `type`
- Type callback props explicitly
- Do not use `React.FC` unless there is a specific reason to do so

```typescript
interface User {
  id: string
  email: string
}

interface UserCardProps {
  user: User
  onSelect: (id: string) => void
}

function UserCard({ user, onSelect }: UserCardProps) {
  return <button onClick={() => onSelect(user.id)}>{user.email}</button>
}
```

### JavaScript Files

- In `.js` and `.jsx` files, use JSDoc when types improve clarity and a TypeScript migration is not practical
- Keep JSDoc aligned with runtime behavior

```javascript
/**
 * @param {{ firstName: string, lastName: string }} user
 * @returns {string}
 */
export function formatUser(user) {
  return `${user.firstName} ${user.lastName}`
}
```

## Immutability

Use spread operator for immutable updates:

```typescript
interface User {
  id: string
  name: string
}

// WRONG: Mutation
function updateUser(user: User, name: string): User {
  user.name = name // MUTATION!
  return user
}

// CORRECT: Immutability
function updateUser(user: Readonly<User>, name: string): User {
  return {
    ...user,
    name
  }
}
```

## Error Handling

Use async/await with try-catch and narrow unknown errors safely:

```typescript
interface User {
  id: string
  email: string
}

declare function riskyOperation(userId: string): Promise<User>

function getErrorMessage(error: unknown): string {
  if (error instanceof Error) {
    return error.message
  }

  return 'Unexpected error'
}

const logger = {
  error: (message: string, error: unknown) => {
    // Replace with your production logger (for example, pino or winston).
  }
}

async function loadUser(userId: string): Promise<User> {
  try {
    const result = await riskyOperation(userId)
    return result
  } catch (error: unknown) {
    logger.error('Operation failed', error)
    throw new Error(getErrorMessage(error))
  }
}
```

## Input Validation

Use Zod for schema-based validation and infer types from the schema:

```typescript
import { z } from 'zod'

const userSchema = z.object({
  email: z.string().email(),
  age: z.number().int().min(0).max(150)
})

type UserInput = z.infer<typeof userSchema>

const validated: UserInput = userSchema.parse(input)
```

## Console.log

- No `console.log` statements in production code
- Use proper logging libraries instead
- See hooks for automatic detection

---
---
paths:
  - "**/*.ts"
  - "**/*.tsx"
  - "**/*.js"
  - "**/*.jsx"
---
# TypeScript/JavaScript Security

> This file extends [common/security.md](../common/security.md) with TypeScript/JavaScript specific content.

## Secret Management

```typescript
// NEVER: Hardcoded secrets
const apiKey = "sk-proj-xxxxx"

// ALWAYS: Environment variables
const apiKey = process.env.API_KEY

if (!apiKey) {
  throw new Error('API_KEY not configured')
}
```

## Agent Support

- Use **security-reviewer** skill for comprehensive security audits

---
# Agile / Scrum SDLC Role-to-Skill Routing

Every task in the SDLC is routed to its owning role and corresponding skills (ECC + Stitch / Taste / Emil), following the handoff chain:
`Business Stakeholder` → `PO` → `BA` → `Solution Designer` → `BE` + `FE` → `QE` → `DevOps` → `PO` *(governed across all phases by `EM` — Engineering Manager)*

| Phase | Role | Core SDLC Tasks | Assigned Skills | Handoff Gate |
| :--- | :--- | :--- | :--- | :--- |
| **0A. Business Discovery** | **Business Stakeholder** *(Domain & Market Analyst)* | Pure-business market & industry analysis, domain knowledge collection, unit-economics & risk research; dynamically uses `/find-skills` to pull vertical-specific skills for the target domain | `market-research`, `deep-research`, `ecommerce-growth-strategy`, `find-skills` *(for domain-specific skill discovery)* | Validated Domain & Business Knowledge Brief delivered to PO |
| **0B. Product Discovery** | **PO** *(Product Owner)* | Opportunity framing, Amazon PR/FAQ Working Backwards narratives, competitor analysis, growth & promo campaigns, KPIs & North Star, backlog prioritization (RICE/MoSCoW), Sprint Goal, Gate 4 Business UAT Go/No-Go, stakeholder alignment, post-launch outcome review | `bmad-prfaq`, `product-brainstorming`, `competitive-brief`, `marketing-campaign`, `roadmap-update`, `release-readiness` *(Gate 4 UAT)*, `metrics-review`, `stakeholder-update` | Prioritized Roadmap, PR/FAQ & Sprint Goal approved; Gate 4 UAT signed off |
| **1. Requirements** | **BA** *(Business Analyst)* | Guided product-brief discovery & AS-IS/TO-BE elicitation, synthesize user feedback, write PRDs/SRS + Mermaid process/sequence/state/ER diagrams, shard into Epics & Stories with Given-When-Then AC & Requirements Traceability Matrix (RTM), map edge cases & dependencies, facilitate Sprint Planning | `bmad-product-brief`, `synthesize-research`, `write-spec`, `design-doc-mermaid`, `bmad-epics-and-stories`, `sprint-planning` | **DoR:** Signed-off PRD/Stories, Diagrams, AC & RTM |
| **2. Design** | **Solution Designer** *(Architect + UI/UX + Gate 2 Checker)* | End-to-end system design & NFR sizing, DDD bounded contexts, cloud/distributed patterns & TCO/DR, ADRs & trade-offs, DB schema/transactions/idempotency, contract-first OpenAPI/event & REST specs, design-time threat → control mapping, SLI/SLO reliability targets, UI/UX canvas exploration, heuristic critique, design tokens & motion specs; **post-build Gate 2 Maker-Checker PR code format & spec-to-code conformance review** | `system-design`, `domain-driven-design`, `cloud-design-patterns`, `cloud-architect`, `architecture`, `documentation-and-adrs`, `ddia-systems`, `postgres-best-practices`, `api-design`, `contract-first`, `threat-mitigation-mapping`, `slo-implementation`, `code-review` *(Gate 2)*, `spec-to-code-compliance` *(Gate 2)*, `impeccable` *(critique / heuristics / personas)*, Stitch (`explore-designs`, `design-critique`), Taste (`design-taste-frontend`, `taste-copywriting`), Emil (`emil-design-eng`) | Approved System Design, ADR, Threat Map, Contract, Schema, SLOs & UI Design; Gate 2 PR & Design Conformance signed off |
| **3A. Build (Server)** | **BE** *(Backend Dev)* | Services, repositories, API/BFF routes, Zod validation, SQL/transactions, zero-downtime DB migrations, OAuth 2.0/token refresh, distributed tracing/instrumentation, external sync & webhooks, typed errors, safe refactoring, unit & integration tests | `backend-patterns`, `api-design`, `contract-first`, `typescript-patterns`, `error-handling`, `postgres-best-practices`, `database-migrations`, `oauth`, `distributed-tracing`, `ddia-systems`, `coding-standards`, `refactoring-patterns`, `safe-refactor`, `tdd-workflow`, `security-review` | Typecheck, unit/integration tests, migrations & security checks pass |
| **3B. Build (Client)** | **FE** *(Frontend Dev)* | React/Next.js App Router UI from design tokens, DTOs & state, compositor-only motion & mobile ergonomics, WCAG/ARIA/focus, safe refactoring, component tests | `frontend-patterns` *(motion delegated to Emil)*, `react-patterns`, `react-performance`, `nextjs-turbopack`, `frontend-a11y`, `web-design-guidelines`, `react-testing`, `typescript-patterns`, `coding-standards`, `refactoring-patterns`, `safe-refactor`, Taste, Emil | Accessible, responsive UI passes build & component tests |
| **4. Verify & Review** | **QE** *(Quality Engineer — Gate 3)* | Test strategy, coverage-gap analysis & requirement-to-test traceability gates, API/contract integration tests, k6 load/stress & chaos fault-injection testing, Playwright E2E flows, click-path & state-collision audits, worst-case UI & layout-shift checks, systematic root-cause debugging, AppSec security review & final quality proof | `testing-strategy`, `test-master`, `bmad-tea-trace`, `api-testing`, `k6`, `chaos-engineering`, `e2e-testing`, `playwright-best-practices`, `react-testing`, `tdd-workflow`, `click-path-audit`, `systematic-debugging`, `security-review`, `verification-loop`, Emil (`break-ui`, `fix-layout-shift`) | **DoD (Gate 3):** Coverage & RTM gates, all unit/API/E2E/load/chaos tests, lint & AppSec security green |
| **5. Release & Ops** | **DevOps** *(Release / SRE — Gate 1 & 5)* | Automated SAST CI setup, evidence-based CAB Go/No-Go release readiness, pre-deployment checklist, feature flags & progressive canary rollouts, GitHub Actions CI/CD pipelines, secrets management & rotation, IaC (Terraform), Docker/runtime & health checks, cloud infra/DR, SLI/SLO alerting, DB backup & rollback triggers, operational runbooks & user/release docs, incident triage & blameless postmortems | `sast-configuration`, `release-readiness`, `deploy-checklist`, `feature-flags-architect`, `deployment-patterns`, `github-actions-templates`, `secrets-management`, `terraform-style-guide`, `cloud-architect`, `slo-implementation`, `chaos-engineering`, `writing-runbooks`, `documentation-writer`, `incident-response`, `postmortem-writing`, `security-review`, `verification-loop` | Gate 1 SAST & Gate 5 CAB Go/No-Go verified; release shipped via progressive rollout, health-checked & rollback-ready |
| **Cross-Phase Governance** | **EM** *(Engineering Manager)* | Delivery execution & daily standups, resource capacity forecasting, DORA metrics & team scaling, tech-debt budgeting & architecture deepening reviews, people growth / performance reviews & calibration, sprint retrospectives & blameless learning culture | `cto-advisor`, `tech-debt`, `improve-codebase-architecture`, `capacity-plan`, `standup`, `performance-review`, `retro`, `stakeholder-update`, `metrics-review`, `postmortem-writing` *(review actions)* | Healthy team capacity, DORA trends, tech-debt budget & retro actions owned |

## Solution Design (Architecture) Single-Owner Mapping

To prevent overlap across ECC's Phase 2 architecture skills, each real-world Solution Design responsibility has **one primary owner**:

| Real-World Responsibility | Primary Skill Owner | Execution Order | Boundary (Do NOT Overlap) |
| :--- | :--- | :---: | :--- |
| **Domain Modeling & Module Boundaries** | `domain-driven-design` | 1 | Defines bounded contexts, aggregates, ubiquitous language & module splits |
| **End-to-End Sizing & NFR Trade-offs** | `system-design` | 2 | Back-of-envelope scale, HA, caching/queues, peak load, RPO/RTO |
| **Distributed Reliability Patterns** | `cloud-design-patterns` | 3 | Picks concrete patterns (retry, circuit breaker, CQRS, outbox, sagas) |
| **Cloud Topology, Cost (TCO) & DR** | `cloud-architect` | 4 | AWS/Azure/GCP service selection, migration strategy, cost optimization & DR |
| **Data Storage, Indexing & Transactions** | `ddia-systems` + `postgres-best-practices` | 5 | Replication/consistency/locking (`ddia-systems`) and SQL/RLS/indexes (`postgres-best-practices`) |
| **REST Conventions & Machine Contracts** | `api-design` + `contract-first` | 6 | Endpoint naming/errors/pagination (`api-design`) and OpenAPI/AsyncAPI/JSON Schema contracts (`contract-first`) |
| **Design-Time Threat → Control Mapping** | `threat-mitigation-mapping` | 7 | Maps design threats to controls & backlog *(code-level review stays in `security-review`)* |
| **Reliability Targets & Error Budgets** | `slo-implementation` | 8 | Defines SLIs, SLOs, error budgets & alert burn-rate rules before DevOps implements |
| **Visual Blueprints & Decision Records** | `design-doc-mermaid` + `architecture` + `documentation-and-adrs` | 9 | Mermaid C4/sequence/ER diagrams (`design-doc-mermaid`), ADR authoring (`architecture`, `documentation-and-adrs`) |

---
# Design & Frontend Skill Orchestration (Zero-Conflict Charter)

To prevent overlap and duplicate work across **Stitch**, **Taste**, **Emil**, and **ECC**, every design/FE concern has **one sole owner**. Never invoke silenced skills for a concern owned by another skill.

## Single Owner per Concern

| Concern | Sole Owner | Explicitly Do NOT Use Here |
| :--- | :--- | :--- |
| **Visual Mockups & Multi-Option Canvas** | **Stitch** (`explore-designs`, `edit-design`, `code-to-design`) | `impeccable` (`new-work`, `generate`), `taste` |
| **Design System Tokens (`DESIGN.md`)** | **Stitch** (`design-md`) + **Taste** (`design-taste-frontend`) | `impeccable` (`document`, `extract`, `init`) |
| **Aesthetic Craft, Layout & Anti-Slop** | **Taste** (`design-taste-frontend`) | `impeccable` (`polish`, `bolder`, `quieter`, `distill`, `colorize`, `typeset`, `layout`) |
| **UX Copy, Labels & Error Messages** | **Taste** (`taste-copywriting`) | `impeccable` (`clarify`) |
| **UX Heuristic, Cognitive Load & Persona Review** | **ECC / Impeccable** (`critique` playbook *only*) | Stitch `design-critique` *(cloud canvas comments only)* |
| **React / Next.js Architecture & Perf** | **ECC** (`frontend-patterns`, `react-patterns`, `react-performance`, `nextjs-turbopack`) | `impeccable` (`optimize`) |
| **Motion, Gestures, Haptics & Mobile Feel** | **Emil** (`emil-design-eng`, `choreograph`, `gestures`, `mobile-native`, `improve-animations`) | `impeccable` (`animate`, `delight`, `overdrive`), `frontend-patterns` |
| **Accessibility & Interface Compliance** | **ECC** (`frontend-a11y`, `web-design-guidelines`) | `impeccable` (`audit`) |
| **Worst-Case Data & Layout Shift (CLS)** | **Emil** (`break-ui`, `fix-layout-shift`) | `impeccable` (`harden`, `adapt`) |
| **Interactive Button / State-Collision Audit** | **ECC** (`click-path-audit`) | `web-design-guidelines`, `systematic-debugging` |
| **Component & E2E Tests** | **ECC** (`react-testing`, `e2e-testing`) | — |

> **Impeccable scope lock:** Restrict `impeccable` strictly to its `critique` playbook (Nielsen 10-heuristics, cognitive load, novice vs. power-user personas). Do not run its other sub-commands when Taste, Emil, or ECC own that concern.

## Ordered 6-Stage Execution Pipeline

1. **Prior Art *(optional)*:** Emil (`ui-research`)
2. **Explore & Direction *(Solution Designer)*:** Stitch (`explore-designs` / `design-md`) → Taste (`design-taste-frontend`)
3. **Pre-Build UX Critique *(Solution Designer)*:** Impeccable (`critique` only) → Taste (`taste-copywriting`)
4. **Build Structure & Logic *(FE Dev)*:** ECC (`frontend-patterns`, `react-patterns`, `react-performance`, `nextjs-turbopack`, `frontend-a11y`) + Taste (`design-taste-frontend`)
5. **Motion & Mobile Polish *(FE Dev)*:** Emil (`emil-design-eng`, `choreograph`, `gestures`, `mobile-native`)
6. **Verify & Stress-Test *(QE)*:** ECC (`web-design-guidelines`, `click-path-audit`, `react-testing`, `e2e-testing`) + Emil (`break-ui`, `fix-layout-shift`)

## Conflict Precedence Ladder

1. **Correctness & Accessibility:** `frontend-a11y` + `click-path-audit` + `web-design-guidelines` override aesthetics or motion.
2. **Motion & Performance:** `emil-design-eng` + `fix-layout-shift` + `react-performance` override any animation/effect from Taste, Stitch, or Impeccable.
3. **Visual Direction & Copy:** `DESIGN.md` + `design-taste-frontend` + `taste-copywriting` override generic suggestions from `impeccable` or `frontend-patterns`.
4. **Simplicity for Junior Users:** `impeccable` (`critique` cognitive-load findings) overrides extra UI chrome or visual density.

---
# How We Work — ECC Operating Charter (Always-On Summary)

> Full team manual (RACI, ceremonies, DoR/DoD checklists, escalation & handoff protocols): [HOW-WE-WORK.md](../HOW-WE-WORK.md)

1. **Right-Size Every Request (4 Tracks):**
   - **T1 Hotfix/Express** *(≤2 files, no schema/API/security)*: `systematic-debugging` → TDD fix → `verification-loop`.
   - **T2 Standard Story**: BA AC → light Design check → BE/FE TDD → QE review → doc update.
   - **T3 Full Feature/Epic** *(multi-screen, schema/API, money/auth/security)*: Full chain `0A → 0B → 1 → 2 → 3A/3B → 4 → 5`, governed by `EM`.
   - **T4 Incident/P0**: `incident-response` → stabilize/rollback → `postmortem-writing` → owned `T1/T2` actions.
2. **Hard Gates (Never Skip):**
   - **DoR:** Clear AC (Given-When-Then) + owned file scope; for `T3`, freeze `contract-first` schema, ADR, threat map & SLOs before coding.
   - **DoD:** Real passing evidence (`typecheck`, tests, build), zero boundary leaks, no secrets/hardcodes, docs updated in the same change, rollback path noted.
3. **Human Approval Stops:** Always ask the user before installing skills/deps, pushing to `main` / opening external PRs, destructive DB migrations, changing auth/encryption/exposure, or mutating live production/ad spend.
4. **Parallel & Single-Owner Rule:** Disjoint file ownership for parallel work; follow the **Solution Design Single-Owner Mapping** (steps 1–9), **Design & FE Zero-Conflict Charter** (stages 1–6), and **Full-Team Overlap Resolution** (`HOW-WE-WORK.md §6A`):
   - **QE E2E:** `playwright-best-practices` supersedes `e2e-testing` for all Playwright work; run `testing-strategy` → `test-master` → `bmad-tea-trace` in order.
   - **Refactor:** `tech-debt` / `improve-codebase-architecture` (find) → `refactoring-patterns` (pick) → `safe-refactor` (test-bracketed edit).
   - **Docs:** `documentation-and-adrs` (ADRs/drift) · `writing-runbooks` (ops procedures) · `documentation-writer` (user guides) · `design-doc-mermaid` (diagrams).
   - **5-Gate Sign-Off Chain (Maker ≠ Checker):** Gate 1 (`sast-configuration` + `verification-loop`) → Gate 2 (`ecc-solution-designer`: `code-review` + `spec-to-code-compliance`) → Gate 3 (`ecc-qe`: `bmad-tea-trace` + `security-review`) → Gate 4 (`ecc-po`: `release-readiness` UAT) → Gate 5 (`ecc-devops`: `release-readiness` + `deploy-checklist` → User approval).
5. **Global Precedence Ladder:** Security/Legal/Financial Accuracy > Correctness & A11y > Reliability & Perf > Simplicity (`impeccable` critique) > Visual Craft & Copy > Speculative Abstraction (YAGNI).
6. **Evidence & Continuity:** Back every completion claim with exact test/command output; use `agent-continuity` (`.agent/SESSION.md`) for cross-session handoffs.



