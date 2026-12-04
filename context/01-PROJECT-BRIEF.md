# 01 — Project Brief

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Defines the high-level mission, scope, hackathon context, and non-goals for **LATCH**.

## Current Approved Information

- **Project Name (APPROVED):** LATCH — AI Agent Security Gateway.
- **Event (APPROVED):** Clash of Commits 2026.
- **Track / Problem Statement ID (APPROVED):** `CYB-02: Live Security Guard for AI Assistants & Tools`.
- **Repository (VERIFIED):** `https://github.com/asvandkanakaraj/latch-ai-security-gateway.git` (branch: `main`).
- **Team Size (APPROVED):** Five developers (Asvand, Aravind, Darshini, Karnika, Lakshana) collaborating dynamically across all technical areas (see [05-TEAM-OWNERSHIP.md](./05-TEAM-OWNERSHIP.md)).
- **Core Product Definition (APPROVED):** LATCH is a deterministic security gateway sitting between enterprise AI agents and the enterprise tools they are permitted to use. It mediates every tool-call proposal by validating identity, permissions, original task scope, arguments, and external destinations before any tool executes.
- **Primary Value Proposition (APPROVED):** AI assistants cannot be trusted to police themselves when reading untrusted content (emails, documents, webpages). LATCH provides independent, non-bypassable, deterministic enforcement at the tool-execution boundary, with human-in-the-loop approvals for sensitive operations and a complete audit trail.

## Decisions

- **Scope Boundary (APPROVED):** V1 targets four isolated, stateful simulated enterprise environments (Email, File Storage, Company Database, Payment Sandbox). No real Gmail, Google Drive, Slack, banking, or payment accounts are required.
- **Deterministic Enforcement (APPROVED):** Security policy decisions must remain deterministic and must not depend solely on an LLM decision.
- **Security Posture (APPROVED):** Fail closed — if policy validation fails or required context is missing, execution is denied.

## Constraints

- Hackathon prototype timeline: prioritize a rock-solid, end-to-end verifiable gateway and four realistic demo scenarios over breadth of integrations.
- Do not fabricate security guarantees (e.g., do not claim 100% immunity to prompt injection; LATCH enforces independent tool-execution authorisation).
- Do not build real external third-party SaaS integrations for V1.

## Unknowns

- Exact hackathon submission deadline, demo duration limit, and judging rubric weights (`UNKNOWN` — tracked in [24-OPEN-QUESTIONS.md](./24-OPEN-QUESTIONS.md) as `OQ-002`).
- Exact LLM provider/model and API quota available for live demo (`UNKNOWN` — tracked as `OQ-003`).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Architecture, Security, Integration, Documentation.
- **Authoritative Sources:** Explicit project-owner requirements in conversation, [02-OFFICIAL-PROBLEM-STATEMENT.md](./02-OFFICIAL-PROBLEM-STATEMENT.md), and [23-DECISIONS-AND-CHANGES.md](./23-DECISIONS-AND-CHANGES.md).
- **How Claims Are Verified:** Checked against verified repository state (`main`) and approved decisions (`DEC-001`–`DEC-009`).
- **Assumptions & Unknowns:** Exact hackathon deadline/rubric (`OQ-002`) and LLM provider (`OQ-003`) remain `UNKNOWN`.
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [00-CONTEXT-INDEX.md](./00-CONTEXT-INDEX.md)
- [02-OFFICIAL-PROBLEM-STATEMENT.md](./02-OFFICIAL-PROBLEM-STATEMENT.md)
- [03-PRODUCT-REQUIREMENTS.md](./03-PRODUCT-REQUIREMENTS.md)
- [05-TEAM-OWNERSHIP.md](./05-TEAM-OWNERSHIP.md)
- [25-DEMO-AND-JUDGING-PLAN.md](./25-DEMO-AND-JUDGING-PLAN.md)
