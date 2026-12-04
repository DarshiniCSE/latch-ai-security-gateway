# 24 — Open Questions

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Tracks every unresolved requirement, missing source document, architectural choice, and integration detail so no developer or AI assistant silently invents answers via assumptions.

## Current Approved Information

- **No Silent Assumptions Rule (APPROVED):** Unresolved items remain `OPEN` here until explicitly answered by the project owner and logged in [23-DECISIONS-AND-CHANGES.md](./23-DECISIONS-AND-CHANGES.md).

## Open Questions Register

| ID | Question | Why It Matters | Owner | Priority | Dependencies | Resolution Status |
| --- | --- | --- | --- | --- | --- | --- |
| `OQ-001` | What is the exact verbatim text of the official `CYB-02: Live Security Guard for AI Assistants & Tools` problem statement? | Priority #1 in the evidence hierarchy; ensures no official requirement or judging criterion is missed. Not present in conversation or repo on 2026-12-04. | Asvand | **P0** | None | `OPEN` |
| `OQ-002` | What are the exact Clash of Commits 2026 submission deadline, demo duration limit, and judging rubric weights? | Governs demo pacing, scenario prioritization, and feature freeze timing. | Asvand | **P1** | `OQ-001` | `OPEN` |
| `OQ-003` | Which LLM API provider and model will power agent tool calling in V1, and should a deterministic mock-agent fallback mode be built for offline/rate-limited demos? | Determines required Python SDK in `backend/requirements.txt` and `.env` setup. | Asvand | **P0** | None | `OPEN` |
| `OQ-004` | Should V1 add `GET /api/v1/approvals` (pending approval queue listing) and an in-UI Demo Scenario / Employee Prompt trigger endpoint (`POST /api/v1/tasks` or `POST /api/v1/agent/run`)? | Darshini needs a clean way to fetch pending approvals for the Approvals view, and live judging needs a smooth trigger flow. | Asvand / Darshini / Lakshana | **P0** | [08-API-CONTRACT.md](./08-API-CONTRACT.md) | `OPEN` |
| `OQ-005` | How should human reviewer identity (`reviewer_id`) be verified on `POST /api/v1/approvals/{approval_id}/decision` in V1 (predefined reviewer role check in SQLite vs. header/token auth)? | Prevents approval spoofing (`T-14`) while staying practical for a hackathon prototype. | Lakshana / Aravind | **P1** | [12-APPROVAL-AND-AUDIT.md](./12-APPROVAL-AND-AUDIT.md) | `OPEN` |
| `OQ-006` | Should `backend/app/agent/` invoke `POST /api/v1/gateway/execute` over local HTTP (`httpx`) or via an in-process gateway service wrapper enforcing the identical Pydantic contract? | Affects local runtime concurrency, error handling, and `backend/requirements.txt`. | Asvand / Aravind | **P1** | [04-SYSTEM-ARCHITECTURE.md](./04-SYSTEM-ARCHITECTURE.md) | `OPEN` |
| `OQ-007` | Should SQLite persistence use Python's built-in `sqlite3` or `SQLAlchemy`, and should `pytest` + `httpx` + `python-dotenv` be added to `backend/requirements.txt`? | Establishes shared DB layer in `backend/app/models/` and automated security testing in `tests/`. | Lakshana / Asvand | **P1** | [09-DATA-MODELS.md](./09-DATA-MODELS.md) | `OPEN` |
| `OQ-008` | Should simulated tool state (emails outbox, file store, DB records, payment ledger) persist in SQLite tables or reset cleanly via a deterministic seed helper on startup/reset? | Ensures repeatable live hackathon demos without stale state corrupting runs. | Karnika / Lakshana | **P1** | [06-ENVIRONMENT-CATALOG.md](./06-ENVIRONMENT-CATALOG.md) | `OPEN` |
| `OQ-009` | How should deterministic task-scope validation map `task_context.objective` to permitted `(tool, action)` capabilities (explicit capability manifest attached at trusted task creation + deterministic rule matching)? | Core enforcement mechanism against indirect prompt injection (`T-01`, `T-07`). | Aravind / Asvand | **P0** | [07-GATEWAY-AND-POLICY-SPEC.md](./07-GATEWAY-AND-POLICY-SPEC.md) | `OPEN` |
| `OQ-010` | Should **all** `payment.initiate_payment` requests trigger `REQUIRE_APPROVAL` in V1, or only amounts above a configured threshold? | Clarifies deterministic policy rule and Scenario 4 demo behaviour. | Aravind | **P1** | [07-GATEWAY-AND-POLICY-SPEC.md](./07-GATEWAY-AND-POLICY-SPEC.md) | `OPEN` |
| `OQ-011` | For duplicate `request_id` replay on `POST /api/v1/gateway/execute`, should the gateway return the previously recorded response (idempotent) or `409 Conflict`? Also, should approved deferred actions re-validate policy right before execution? | Finalises `DEC-007` and `T-13` replay protection semantics. | Aravind / Lakshana | **P1** | [08-API-CONTRACT.md](./08-API-CONTRACT.md) | `OPEN` |
| `OQ-012` | Should the initial `docs/` directory be kept in sync as a concise public summary or deprecated in favour of `context/`? | Prevents future documentation drift between `docs/` and `context/`. | Asvand | **P2** | None | `OPEN` |
| `OQ-013` | Which exact SVG gate/bracket logo variant and offline-safe font stack (`Inter` + `JetBrains Mono` self-hosted vs. system sans/mono) are approved for the frontend? | Ensures crisp visual identity even on offline hackathon Wi-Fi. | Darshini / Asvand | **P2** | [16-BRAND-IDENTITY.md](./16-BRAND-IDENTITY.md) | `OPEN` |

## Decisions

- None yet; resolving each question will append a decision to [23-DECISIONS-AND-CHANGES.md](./23-DECISIONS-AND-CHANGES.md).

## Constraints

- Do not proceed with conflicting assumptions on P0 questions (`OQ-001`, `OQ-003`, `OQ-004`, `OQ-009`).

## Unknowns

- All 13 items above are currently `OPEN`.

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Documentation, Architecture, API, Data schema, Security.
- **Authoritative Sources:** All `UNKNOWN` and unresolved `PROPOSED` items identified across `context/00`–`30` and `context/dataset/`.
- **How Claims Are Verified:** Automated cross-reference check ensures every `OQ-XXX` mentioned in any `context/` document is defined in this register; no open question is silently resolved.
- **Assumptions & Unknowns:** All 13 items (`OQ-001`–`OQ-013`) remain `OPEN` pending project-owner input.
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [00-CONTEXT-INDEX.md](./00-CONTEXT-INDEX.md)
- [02-OFFICIAL-PROBLEM-STATEMENT.md](./02-OFFICIAL-PROBLEM-STATEMENT.md)
- [23-DECISIONS-AND-CHANGES.md](./23-DECISIONS-AND-CHANGES.md)
