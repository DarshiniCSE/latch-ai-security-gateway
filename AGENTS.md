# LATCH — Coding Agent Operating Instructions (`AGENTS.md`)

**Last Updated:** 2026-12-04  
**Repository:** `https://github.com/asvandkanakaraj/latch-ai-security-gateway.git`  
**Branch:** `main` (main-only collaboration; do not create feature branches unless explicitly approved)

---

## Mandatory Pre-Work & Execution Protocol

Every coding agent or AI assistant working in this repository **must** follow these 12 non-negotiable rules:

1. **Read `context/00-CONTEXT-INDEX.md` first** before planning, designing, coding, integrating, or debugging.
2. **Read `context/19-HALLUCINATION-PREVENTION.md`** and enforce all 15 hallucination-prevention categories and claim classifications (`VERIFIED`, `APPROVED`, `PROPOSED`, `ASSUMED`, `UNKNOWN`).
3. **Read all relevant technical context documents** for the domain you are touching (architecture, gateway/policy, API contract, data models, LLM/agent fundamentals, prompt injection, enterprise deployment, frontend design system, dataset plans).
4. **Inspect existing implementation before modifying it.** Never assume a file, route, table, schema, or helper exists without reading it directly.
5. **Inspect the current API and data contracts** (`context/08-API-CONTRACT.md`, `context/09-DATA-MODELS.md`, and `backend/app/schemas/`). Never silently change shared field names, enums, or endpoint paths.
6. **Re-check relevant context while working** to ensure your implementation, error handling, and tests remain aligned with approved constraints.
7. **Record important decisions** in `context/23-DECISIONS-AND-CHANGES.md` (mark unapproved recommendations `PROPOSED`, never `APPROVED`).
8. **Update `context/22-IMPLEMENTATION-STATUS.md` only using verified evidence** (actual files inspected and actual commands/tests executed).
9. **Record unresolved questions** in `context/24-OPEN-QUESTIONS.md` instead of silently inventing answers via assumptions.
10. **Never silently contradict approved decisions.** If a change affects architecture, security boundaries, or shared contracts, stop and request explicit project-owner approval.
11. **Never claim tests passed without running them** and directly observing their exit code and output.
12. **Never claim a tool was blocked without verifying that it was not invoked** (`executed == false`, zero tool-side state mutation, and recorded audit event).

---

## Discrepancy & Documentation Honesty Rules

- **If `context/` documents and source code disagree:** **STOP** immediately and report the exact discrepancy (which file, which line/contract, affected components, and safest proposed resolution). Do not silently pick one side.
- **Documentation is NOT proof of implementation:** Do not treat the existence of a spec in `context/` or `docs/` as evidence that an endpoint, database table, policy rule, tool sandbox, or UI view has been built.
- **Dynamic team workflow:** Per `context/05-TEAM-OWNERSHIP.md`, any of the five team members can be dynamically assigned to any technical area based on tasks, availability, skills, and dependencies. Always coordinate edits to shared files and run `git status` before making changes.

---

## Security & Fail-Closed Invariants

- Agents must **never** bypass the LATCH gateway to execute connected tools.
- The deterministic policy engine — **not** an LLM — is the final authoritative security decision-maker.
- Content detection (e.g., prompt-injection classification) is separate from action authorisation.
- Missing identity, missing trusted task context, or policy evaluation failure must **fail closed** (deny execution).
- Never expose real API keys, tokens, or secrets in code, logs, audit records, screenshots, or commits.
