# 00 — LATCH Context Index

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Canonical navigation index, recommended reading order, authority map, and mandatory pre-work protocol for the `context/` knowledge base of **LATCH — AI Agent Security Gateway** (Clash of Commits 2026, Problem Statement `CYB-02`).

## Mandatory Pre-Work Protocol (APPROVED)

Before planning, coding, modifying, integrating, debugging, or designing any part of LATCH, every developer and coding agent (see root [`AGENTS.md`](../AGENTS.md)) **must**:

1. Read this index (`context/00-CONTEXT-INDEX.md`).
2. Read [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).
3. Read the relevant domain-specific context documents listed below.
4. Inspect the actual existing source code, schemas, tests, and configuration.
5. Compare the implementation with the documented requirements.
6. Identify conflicts, missing information, and assumptions.
7. Only then propose or perform work.

> **Conflict Rule (APPROVED):** Do not blindly follow outdated docs if source code or an explicitly approved decision has changed. If documentation and implementation disagree, stop, record the discrepancy, identify affected components, propose the safest resolution, and wait for approval if the change affects architecture or shared contracts.

## Current Approved Information

- **Repository (VERIFIED):** `https://github.com/asvandkanakaraj/latch-ai-security-gateway.git` on `main`.
- **Canonical format (APPROVED):** Markdown inside `context/` is canonical. PDFs are used only for original reference documents in `context/references/` or deliberate exported snapshots.
- **Dynamic Team Collaboration (APPROVED — `DEC-008`):** Five developers (Asvand, Aravind, Darshini, Karnika, Lakshana) collaborate dynamically across all technical areas with no permanent exclusive module restrictions (see [05-TEAM-OWNERSHIP.md](./05-TEAM-OWNERSHIP.md)).

---

## Recommended Reading Order

1. **Start Here (Orientation & Rules):** [00-CONTEXT-INDEX.md](./00-CONTEXT-INDEX.md) → [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md) → [01-PROJECT-BRIEF.md](./01-PROJECT-BRIEF.md) → [02-OFFICIAL-PROBLEM-STATEMENT.md](./02-OFFICIAL-PROBLEM-STATEMENT.md)
2. **Core Architecture & Contracts:** [03-PRODUCT-REQUIREMENTS.md](./03-PRODUCT-REQUIREMENTS.md) → [04-SYSTEM-ARCHITECTURE.md](./04-SYSTEM-ARCHITECTURE.md) → [07-GATEWAY-AND-POLICY-SPEC.md](./07-GATEWAY-AND-POLICY-SPEC.md) → [08-API-CONTRACT.md](./08-API-CONTRACT.md) → [09-DATA-MODELS.md](./09-DATA-MODELS.md)
3. **AI & Security Fundamentals:** [26-LLM-AND-MODEL-FUNDAMENTALS.md](./26-LLM-AND-MODEL-FUNDAMENTALS.md) → [27-AI-AGENT-AND-ORCHESTRATION-FUNDAMENTALS.md](./27-AI-AGENT-AND-ORCHESTRATION-FUNDAMENTALS.md) → [28-PROMPT-INJECTION-AND-THREAT-DETECTION.md](./28-PROMPT-INJECTION-AND-THREAT-DETECTION.md) → [30-END-TO-END-EXECUTION-AND-ATTACK-LIFECYCLE.md](./30-END-TO-END-EXECUTION-AND-ATTACK-LIFECYCLE.md)
4. **Environments, Security Testing & Enterprise Context:** [06-ENVIRONMENT-CATALOG.md](./06-ENVIRONMENT-CATALOG.md) → [10-AGENT-ORCHESTRATION.md](./10-AGENT-ORCHESTRATION.md) → [11-TOOL-EXECUTION-LIFECYCLE.md](./11-TOOL-EXECUTION-LIFECYCLE.md) → [12-APPROVAL-AND-AUDIT.md](./12-APPROVAL-AND-AUDIT.md) → [13-THREAT-MODEL.md](./13-THREAT-MODEL.md) → [14-ATTACK-SCENARIOS.md](./14-ATTACK-SCENARIOS.md) → [15-SECURITY-TEST-PLAN.md](./15-SECURITY-TEST-PLAN.md) → [29-REAL-WORLD-ENTERPRISE-DEPLOYMENT.md](./29-REAL-WORLD-ENTERPRISE-DEPLOYMENT.md)
5. **Frontend & Brand:** [16-BRAND-IDENTITY.md](./16-BRAND-IDENTITY.md) → [17-FRONTEND-DESIGN-SYSTEM.md](./17-FRONTEND-DESIGN-SYSTEM.md) → [18-AI-SLOP-AVOIDANCE-500.md](./18-AI-SLOP-AVOIDANCE-500.md)
6. **Dataset Planning:** [dataset/DATASET-GENERATION-PLAN.md](./dataset/DATASET-GENERATION-PLAN.md) → [dataset/DATASET-SCHEMA-PLAN.md](./dataset/DATASET-SCHEMA-PLAN.md) → [dataset/DATASET-VALIDATION-PLAN.md](./dataset/DATASET-VALIDATION-PLAN.md)
7. **Execution, Status & Governance:** [05-TEAM-OWNERSHIP.md](./05-TEAM-OWNERSHIP.md) → [20-TECH-STACK-AND-DEPENDENCIES.md](./20-TECH-STACK-AND-DEPENDENCIES.md) → [21-DEVELOPMENT-WORKFLOW.md](./21-DEVELOPMENT-WORKFLOW.md) → [22-IMPLEMENTATION-STATUS.md](./22-IMPLEMENTATION-STATUS.md) → [23-DECISIONS-AND-CHANGES.md](./23-DECISIONS-AND-CHANGES.md) → [24-OPEN-QUESTIONS.md](./24-OPEN-QUESTIONS.md) → [25-DEMO-AND-JUDGING-PLAN.md](./25-DEMO-AND-JUDGING-PLAN.md)

---

## Key Document Groups & Authority Map

- **Critical Architecture Documents:** [04-SYSTEM-ARCHITECTURE.md](./04-SYSTEM-ARCHITECTURE.md), [07-GATEWAY-AND-POLICY-SPEC.md](./07-GATEWAY-AND-POLICY-SPEC.md), [08-API-CONTRACT.md](./08-API-CONTRACT.md), [09-DATA-MODELS.md](./09-DATA-MODELS.md), [10-AGENT-ORCHESTRATION.md](./10-AGENT-ORCHESTRATION.md), [11-TOOL-EXECUTION-LIFECYCLE.md](./11-TOOL-EXECUTION-LIFECYCLE.md), [26-LLM-AND-MODEL-FUNDAMENTALS.md](./26-LLM-AND-MODEL-FUNDAMENTALS.md), [27-AI-AGENT-AND-ORCHESTRATION-FUNDAMENTALS.md](./27-AI-AGENT-AND-ORCHESTRATION-FUNDAMENTALS.md), [29-REAL-WORLD-ENTERPRISE-DEPLOYMENT.md](./29-REAL-WORLD-ENTERPRISE-DEPLOYMENT.md), [30-END-TO-END-EXECUTION-AND-ATTACK-LIFECYCLE.md](./30-END-TO-END-EXECUTION-AND-ATTACK-LIFECYCLE.md).
- **Security Documents:** [07-GATEWAY-AND-POLICY-SPEC.md](./07-GATEWAY-AND-POLICY-SPEC.md), [12-APPROVAL-AND-AUDIT.md](./12-APPROVAL-AND-AUDIT.md), [13-THREAT-MODEL.md](./13-THREAT-MODEL.md), [14-ATTACK-SCENARIOS.md](./14-ATTACK-SCENARIOS.md), [15-SECURITY-TEST-PLAN.md](./15-SECURITY-TEST-PLAN.md), [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md), [28-PROMPT-INJECTION-AND-THREAT-DETECTION.md](./28-PROMPT-INJECTION-AND-THREAT-DETECTION.md).
- **Dataset Planning Documents:** [dataset/DATASET-GENERATION-PLAN.md](./dataset/DATASET-GENERATION-PLAN.md), [dataset/DATASET-SCHEMA-PLAN.md](./dataset/DATASET-SCHEMA-PLAN.md), [dataset/DATASET-VALIDATION-PLAN.md](./dataset/DATASET-VALIDATION-PLAN.md).

### Authoritative Document Per Decision Domain

| Decision Domain | Authoritative Document |
| --- | --- |
| Official hackathon requirements (`CYB-02`) | [02-OFFICIAL-PROBLEM-STATEMENT.md](./02-OFFICIAL-PROBLEM-STATEMENT.md) *(currently `NEEDS REVIEW` / `OQ-001`)* |
| Approved architectural & product decisions | [23-DECISIONS-AND-CHANGES.md](./23-DECISIONS-AND-CHANGES.md) |
| Enforcement boundary & component roles | [04-SYSTEM-ARCHITECTURE.md](./04-SYSTEM-ARCHITECTURE.md) |
| Deterministic policy & fail-closed rules | [07-GATEWAY-AND-POLICY-SPEC.md](./07-GATEWAY-AND-POLICY-SPEC.md) |
| REST endpoints, payloads & status codes | [08-API-CONTRACT.md](./08-API-CONTRACT.md) *(currently `PROPOSED`)* |
| Domain entities & SQLite models | [09-DATA-MODELS.md](./09-DATA-MODELS.md) *(currently `PROPOSED`)* |
| Dynamic team workflow & shared interfaces | [05-TEAM-OWNERSHIP.md](./05-TEAM-OWNERSHIP.md) & [21-DEVELOPMENT-WORKFLOW.md](./21-DEVELOPMENT-WORKFLOW.md) |
| Visual brand, palette & UI quality rules | [16-BRAND-IDENTITY.md](./16-BRAND-IDENTITY.md), [17-FRONTEND-DESIGN-SYSTEM.md](./17-FRONTEND-DESIGN-SYSTEM.md), [18-AI-SLOP-AVOIDANCE-500.md](./18-AI-SLOP-AVOIDANCE-500.md) |
| Anti-hallucination & evidence classification | [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md) |
| Verified current build & test status | [22-IMPLEMENTATION-STATUS.md](./22-IMPLEMENTATION-STATUS.md) + actual source code |
| Unresolved questions & blockers | [24-OPEN-QUESTIONS.md](./24-OPEN-QUESTIONS.md) |

---

## Complete Document Directory

| # | Document | Purpose | Status |
| --- | --- | --- | --- |
| 00 | [00-CONTEXT-INDEX.md](./00-CONTEXT-INDEX.md) | Master index, reading order, authority map & pre-work protocol | DRAFT |
| 01 | [01-PROJECT-BRIEF.md](./01-PROJECT-BRIEF.md) | Project mission, scope, hackathon context & non-goals | DRAFT |
| 02 | [02-OFFICIAL-PROBLEM-STATEMENT.md](./02-OFFICIAL-PROBLEM-STATEMENT.md) | Verbatim official `CYB-02` problem statement (awaiting verbatim text) | NEEDS REVIEW |
| 03 | [03-PRODUCT-REQUIREMENTS.md](./03-PRODUCT-REQUIREMENTS.md) | Functional & non-functional requirements for LATCH V1 | DRAFT |
| 04 | [04-SYSTEM-ARCHITECTURE.md](./04-SYSTEM-ARCHITECTURE.md) | System architecture, component roles & non-bypass enforcement boundary | DRAFT |
| 05 | [05-TEAM-OWNERSHIP.md](./05-TEAM-OWNERSHIP.md) | Dynamic team workflow, shared interfaces & coordination rules | DRAFT |
| 06 | [06-ENVIRONMENT-CATALOG.md](./06-ENVIRONMENT-CATALOG.md) | Four V1 simulated enterprise environments & deferred future extensions | DRAFT |
| 07 | [07-GATEWAY-AND-POLICY-SPEC.md](./07-GATEWAY-AND-POLICY-SPEC.md) | Gateway pipeline, deterministic policy rules & fail-closed behaviour | DRAFT |
| 08 | [08-API-CONTRACT.md](./08-API-CONTRACT.md) | Shared REST API contract (`PROPOSED` `/api/v1/*` + verified `/health`) | DRAFT |
| 09 | [09-DATA-MODELS.md](./09-DATA-MODELS.md) | Core domain entities, Pydantic schemas & SQLite models (`PROPOSED`) | DRAFT |
| 10 | [10-AGENT-ORCHESTRATION.md](./10-AGENT-ORCHESTRATION.md) | LLM tool-calling orchestrator, trusted task context & gateway responses | DRAFT |
| 11 | [11-TOOL-EXECUTION-LIFECYCLE.md](./11-TOOL-EXECUTION-LIFECYCLE.md) | Tool invocation state machine, execution invariants & failure modes | DRAFT |
| 12 | [12-APPROVAL-AND-AUDIT.md](./12-APPROVAL-AND-AUDIT.md) | Human-in-the-loop approval lifecycle & append-only audit log | DRAFT |
| 13 | [13-THREAT-MODEL.md](./13-THREAT-MODEL.md) | 15-threat security model with mitigations, tests & known limitations | DRAFT |
| 14 | [14-ATTACK-SCENARIOS.md](./14-ATTACK-SCENARIOS.md) | Concrete adversarial scenarios for validation and demonstration | DRAFT |
| 15 | [15-SECURITY-TEST-PLAN.md](./15-SECURITY-TEST-PLAN.md) | Security verification matrix, bypass tests & failure-path tests | DRAFT |
| 16 | [16-BRAND-IDENTITY.md](./16-BRAND-IDENTITY.md) | LATCH brand personality, light-theme palette & gate/bracket logo direction | DRAFT |
| 17 | [17-FRONTEND-DESIGN-SYSTEM.md](./17-FRONTEND-DESIGN-SYSTEM.md) | Enterprise UI tokens, typography, layout & live-data honesty rules | DRAFT |
| 18 | [18-AI-SLOP-AVOIDANCE-500.md](./18-AI-SLOP-AVOIDANCE-500.md) | 500-item frontend design anti-pattern catalogue (25 categories × 20) | DRAFT |
| 19 | [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md) | 15-category anti-hallucination policy, 20 domain rules & evidence hierarchy | DRAFT |
| 20 | [20-TECH-STACK-AND-DEPENDENCIES.md](./20-TECH-STACK-AND-DEPENDENCIES.md) | Approved stack, verified local runtimes & minimal dependency policy | DRAFT |
| 21 | [21-DEVELOPMENT-WORKFLOW.md](./21-DEVELOPMENT-WORKFLOW.md) | Main-only Git collaboration rules & contract-change discipline | DRAFT |
| 22 | [22-IMPLEMENTATION-STATUS.md](./22-IMPLEMENTATION-STATUS.md) | Verified implementation & test status tracker | DRAFT |
| 23 | [23-DECISIONS-AND-CHANGES.md](./23-DECISIONS-AND-CHANGES.md) | Architectural, product & workflow decision log | DRAFT |
| 24 | [24-OPEN-QUESTIONS.md](./24-OPEN-QUESTIONS.md) | Unresolved questions (`OQ-001`–`OQ-013`) & priorities | DRAFT |
| 25 | [25-DEMO-AND-JUDGING-PLAN.md](./25-DEMO-AND-JUDGING-PLAN.md) | Live demo scenarios, 11-step primary walkthrough & observable evidence | DRAFT |
| 26 | [26-LLM-AND-MODEL-FUNDAMENTALS.md](./26-LLM-AND-MODEL-FUNDAMENTALS.md) | First-principles LLM concepts, tool calling & why LLMs aren't security authorities | DRAFT |
| 27 | [27-AI-AGENT-AND-ORCHESTRATION-FUNDAMENTALS.md](./27-AI-AGENT-AND-ORCHESTRATION-FUNDAMENTALS.md) | Agent vs. LLM, orchestrator loops, trusted context & LATCH communication | DRAFT |
| 28 | [28-PROMPT-INJECTION-AND-THREAT-DETECTION.md](./28-PROMPT-INJECTION-AND-THREAT-DETECTION.md) | Attack classes, 8 detection methods & separation of detection vs. authorisation | DRAFT |
| 29 | [29-REAL-WORLD-ENTERPRISE-DEPLOYMENT.md](./29-REAL-WORLD-ENTERPRISE-DEPLOYMENT.md) | Hackathon simulation vs. real enterprise integrations vs. production controls | DRAFT |
| 30 | [30-END-TO-END-EXECUTION-AND-ATTACK-LIFECYCLE.md](./30-END-TO-END-EXECUTION-AND-ATTACK-LIFECYCLE.md) | 8 end-to-end execution, attack, failure & bypass sequence diagrams | DRAFT |

### Supporting & Dataset Planning Documents

| Path | Purpose | Status |
| --- | --- | --- |
| [dataset/DATASET-GENERATION-PLAN.md](./dataset/DATASET-GENERATION-PLAN.md) | 22 dataset families & cross-dataset relationships (planning only) | DRAFT |
| [dataset/DATASET-SCHEMA-PLAN.md](./dataset/DATASET-SCHEMA-PLAN.md) | Proposed fields, sensitivity, lifecycle types & dependencies (planning only) | DRAFT |
| [dataset/DATASET-VALIDATION-PLAN.md](./dataset/DATASET-VALIDATION-PLAN.md) | 10-dimension dataset validation & zero-secret verification plan | DRAFT |
| [references/README.md](./references/README.md) | Storage guide for original external reference artifacts (e.g., official PDFs) | DRAFT |
| [templates/context-doc-template.md](./templates/context-doc-template.md) | Reusable template for new `context/` documents | DRAFT |
| [`../AGENTS.md`](../AGENTS.md) | Root operating instructions for all coding agents | DRAFT |
| [`../dataset/README.md`](../dataset/README.md) | Generated synthetic enterprise dataset & 200-scenario evaluation suite guide | DRAFT |
| [`../dataset/manifest.json`](../dataset/manifest.json) | Generated dataset version, seed, record counts & validation metadata | DRAFT |

## Decisions

- **DEC-001 (APPROVED):** `context/` is the canonical project knowledge base in Markdown.
- **DEC-008 (APPROVED):** Dynamic team task assignment replaces permanent exclusive technical ownership.
- **DEC-009 (APPROVED):** Root `AGENTS.md`, document-level `Hallucination Prevention & Verification` sections, AI fundamentals (`26`–`30`), and dataset planning docs (`context/dataset/`) are part of the canonical knowledge base.

## Constraints

- Never treat `context/` as a substitute for inspecting real source code and test results.
- Never promote `PROPOSED` or `ASSUMED` content to `APPROVED` without explicit project-owner approval.

## Unknowns

- Whether the initial `docs/` directory should later be retired or kept as a lightweight public summary mirror of `context/` (`OQ-012`).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Documentation, Implementation, Architecture.
- **Authoritative Sources:** Direct filesystem inspection of `context/`, `AGENTS.md`, `backend/`, `frontend/`, and [23-DECISIONS-AND-CHANGES.md](./23-DECISIONS-AND-CHANGES.md).
- **How Claims Are Verified:** Automated link-integrity and document-count check across all Markdown files in `context/`.
- **Assumptions & Unknowns:** Disposition of `docs/` vs. `context/` (`OQ-012`) and missing verbatim `CYB-02` statement (`OQ-001`).
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [01-PROJECT-BRIEF.md](./01-PROJECT-BRIEF.md)
- [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)
- [23-DECISIONS-AND-CHANGES.md](./23-DECISIONS-AND-CHANGES.md)
- [24-OPEN-QUESTIONS.md](./24-OPEN-QUESTIONS.md)
