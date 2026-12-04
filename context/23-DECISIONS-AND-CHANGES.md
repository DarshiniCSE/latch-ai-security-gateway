# 23 — Decisions and Changes Log

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Records all architectural, product, security, design, and workflow decisions with rationale, impact, and approval status.

## Current Approved Information

### Decision Log

| Decision ID | Date | Question | Options Considered | Approved / Proposed Choice | Reason | Impact | Related Documents | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `DEC-001` | 2026-12-04 | Where does canonical project knowledge live and in what format? | Loose docs/PDFs vs. structured Markdown `context/` folder | Markdown `context/` folder as canonical knowledge base; PDFs only in `context/references/` | Easy to diff, review, and inspect alongside code on `main`. | All developers inspect `context/` before every task. | [00-CONTEXT-INDEX.md](./00-CONTEXT-INDEX.md) | `APPROVED` |
| `DEC-002` | 2026-12-04 | What Git branching strategy will the five developers use? | Feature branches + PRs vs. main-only collaboration | Main-only collaboration on `main` (no feature branches unless explicitly approved) | Fast hackathon coordination with clean shared interfaces. | Requires pulling `main` first and coordinating shared-file edits. | [21-DEVELOPMENT-WORKFLOW.md](./21-DEVELOPMENT-WORKFLOW.md) | `APPROVED` |
| `DEC-003` | 2026-12-04 | What is the core technology stack? | Various web/DB stacks | Frontend: React + TypeScript + Vite; Backend: Python + FastAPI + Pydantic; Storage: SQLite; AI: LLM API with tool calling | Minimal setup, strong typing, local reproducibility, fast iteration. | Constrains dependencies and local runtime requirements. | [20-TECH-STACK-AND-DEPENDENCIES.md](./20-TECH-STACK-AND-DEPENDENCIES.md) | `APPROVED` |
| `DEC-004` | 2026-12-04 | Who makes the final security authorisation decision? | LLM-only guard vs. deterministic policy engine (optional LLM advisory signals) | Deterministic policy engine is authoritative; fail closed on errors or missing context; content detection separated from action authorisation | LLMs are susceptible to prompt injection and non-determinism. | Gateway enforces deterministic rules; agents cannot bypass gateway. | [04-SYSTEM-ARCHITECTURE.md](./04-SYSTEM-ARCHITECTURE.md), [07-GATEWAY-AND-POLICY-SPEC.md](./07-GATEWAY-AND-POLICY-SPEC.md), [28-PROMPT-INJECTION-AND-THREAT-DETECTION.md](./28-PROMPT-INJECTION-AND-THREAT-DETECTION.md) | `APPROVED` |
| `DEC-005` | 2026-12-04 | Should V1 connect to real external SaaS accounts or local simulators? | Real Gmail/Drive/Stripe OAuth vs. isolated stateful local simulators | Four isolated stateful simulators (Email, File Storage, Database, Payment); zero real money or real external accounts | Eliminates OAuth/sandbox risk and enables repeatable attack demos. | Browser/Slack/Calendar/Terminal deferred; enterprise integrations documented separately in doc `29`. | [06-ENVIRONMENT-CATALOG.md](./06-ENVIRONMENT-CATALOG.md), [29-REAL-WORLD-ENTERPRISE-DEPLOYMENT.md](./29-REAL-WORLD-ENTERPRISE-DEPLOYMENT.md) | `APPROVED` |
| `DEC-006` | 2026-12-04 | What visual theme and brand direction should the frontend follow? | Dark neon hacker theme vs. light-theme-first enterprise SaaS | Light-theme-first (`#F5F7FA`/`#FFFFFF`/`#172033`/`#2563EB`), semantic status colours, gate/bracket logo concept, zero fake data | Builds enterprise trust, high projector legibility, avoids AI-slop clichés. | All UI work follows design system and 500-item anti-pattern checklist. | [16-BRAND-IDENTITY.md](./16-BRAND-IDENTITY.md), [17-FRONTEND-DESIGN-SYSTEM.md](./17-FRONTEND-DESIGN-SYSTEM.md), [18-AI-SLOP-AVOIDANCE-500.md](./18-AI-SLOP-AVOIDANCE-500.md) | `APPROVED` |
| `DEC-007` | 2026-12-04 | What is the shared gateway execution endpoint and decision enum? | Custom per-tool endpoints vs. unified `POST /api/v1/gateway/execute` with `ALLOW`/`BLOCK`/`REQUIRE_APPROVAL` | Unified `POST /api/v1/gateway/execute` returning `ALLOW`, `BLOCK`, or `REQUIRE_APPROVAL` | Single non-bypassable enforcement boundary and clean audit schema. | Shared contract across all modules; awaiting final schema sign-off. | [08-API-CONTRACT.md](./08-API-CONTRACT.md) | `PROPOSED` |
| `DEC-008` | 2026-12-04 | Should the five developers have permanent exclusive technical module ownership? | Permanent exclusive module silos vs. dynamic task assignment across all areas | Dynamic task assignment based on tasks, availability, skills, dependencies, parallelism, and integration needs (no permanent exclusive ownership) | Maximises hackathon velocity and removes single-person bottlenecks while preserving shared-interface discipline. | Updated `05-TEAM-OWNERSHIP.md` and removed exclusive ownership claims across `context/`. | [05-TEAM-OWNERSHIP.md](./05-TEAM-OWNERSHIP.md), [21-DEVELOPMENT-WORKFLOW.md](./21-DEVELOPMENT-WORKFLOW.md) | `APPROVED` |
| `DEC-009` | 2026-12-04 | How should coding agents and documents enforce hallucination prevention and AI fundamentals? | Ad-hoc doc reading vs. root `AGENTS.md` + per-document safeguard section + AI/enterprise/dataset planning docs | Create root `AGENTS.md`, require `Hallucination Prevention & Verification` in every `context/*.md`, add docs `26`–`30` and `context/dataset/` planning docs | Eliminates undocumented assumptions and keeps all contributors aligned on LLM, agent, security, and enterprise realities. | All 36 `context/` docs + `AGENTS.md` validated for links and safeguards. | [`../AGENTS.md`](../AGENTS.md), [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md), [00-CONTEXT-INDEX.md](./00-CONTEXT-INDEX.md) | `APPROVED` |
| `DEC-010` | 2026-12-04 | Where and how is the synthetic evaluation dataset stored and generated? | Ad-hoc mock records vs. deterministic JSON source of truth under root `dataset/` | Store generated synthetic JSON datasets, schemas, manifest, and stdlib generator/validator scripts in root `dataset/` (`seed=20261204`, 200 scenarios: 100 legitimate / 100 malicious), keeping `context/dataset/` planning docs intact | Portable, reproducible, zero extra dependencies, and clean separation between planning docs and generated artifacts. | 52 JSON files + 4 Python scripts generated and verified (`7/7` invariant tests pass); backend integration awaits approval. | [`../dataset/README.md`](../dataset/README.md), [`../dataset/manifest.json`](../dataset/manifest.json), [22-IMPLEMENTATION-STATUS.md](./22-IMPLEMENTATION-STATUS.md) | `APPROVED` |

## Decisions

- Every breaking change to an approved decision or API contract must be appended here before implementation.

## Constraints

- Never mark a `PROPOSED` decision as `APPROVED` without explicit project-owner confirmation.

## Unknowns

- Pending decisions tracked as open questions in [24-OPEN-QUESTIONS.md](./24-OPEN-QUESTIONS.md).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Documentation, Architecture, API, Security.
- **Authoritative Sources:** Explicit user instructions and approvals in conversation.
- **How Claims Are Verified:** Every `APPROVED` row traces directly to an explicit instruction from the project owner; unapproved contracts (`DEC-007`) remain strictly `PROPOSED`.
- **Assumptions & Unknowns:** Open decisions remain tracked in [24-OPEN-QUESTIONS.md](./24-OPEN-QUESTIONS.md).
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [00-CONTEXT-INDEX.md](./00-CONTEXT-INDEX.md)
- [22-IMPLEMENTATION-STATUS.md](./22-IMPLEMENTATION-STATUS.md)
- [24-OPEN-QUESTIONS.md](./24-OPEN-QUESTIONS.md)
