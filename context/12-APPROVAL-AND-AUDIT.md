# 12 — Approval Workflow & Audit Logging

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Defines the human-in-the-loop approval lifecycle and immutable audit logging requirements in `backend/app/approvals/`, `backend/app/audit/`, and `backend/app/models/` (dynamically assigned; see [05-TEAM-OWNERSHIP.md](./05-TEAM-OWNERSHIP.md)).

## Current Approved Information

### Human Approval Workflow (APPROVED CORE)

1. **Creation:** Triggered exclusively when the deterministic policy engine returns `REQUIRE_APPROVAL` (e.g., `payment.initiate_payment`).
2. **Pending State:** Stored in SQLite with `status = "PENDING"`, preserving the exact original `request_id`, `agent_id`, `employee_id`, `task_id`, `tool`, `action`, `arguments`, and policy `reason`. No tool executes while `PENDING`.
3. **Human Decision (`POST /api/v1/approvals/{approval_id}/decision` — `PROPOSED`):**
   - **`APPROVE`:** Validates reviewer identity/role, transitions status atomically from `PENDING` → `APPROVED`, executes the exact stored tool action (never allowing the reviewer or agent to silently swap arguments), records `executed` and `execution_result`, and writes a new audit event.
   - **`REJECT`:** Transitions status from `PENDING` → `REJECTED`, never calls the tool (`executed = false`), and writes a new audit event.
4. **Single-Use Protection:** Attempting to decide an already `APPROVED` or `REJECTED` approval returns `409 Conflict` and never re-executes the tool.

### Audit Logging Requirements (APPROVED CORE)

- **Mandatory Coverage:** Every gateway evaluation (`ALLOW`, `BLOCK`, `REQUIRE_APPROVAL`), tool execution failure, and human approval decision (`APPROVED`, `REJECTED`) must write an audit event to SQLite.
- **Immutability:** Audit events are append-only; no API endpoint may edit or delete audit rows.
- **Integrity & Honesty:** Never fabricate audit events, synthetic timestamps, or fake execution results. Timestamps must be generated server-side in UTC ISO-8601 format at the actual moment of recording.
- **Secret Hygiene:** Redact sensitive argument values (e.g., tokens, keys, passwords) before persisting or returning audit payloads.
- **Retrieval (`GET /api/v1/audit/events` — `PROPOSED`):** Supports reverse-chronological listing with optional filtering by `decision`, `agent_id`, `employee_id`, and `limit`.

## Decisions

- **Separate Audit Events for Proposal vs. Resolution (PROPOSED):** A `REQUIRE_APPROVAL` request generates `evt_A` (decision `REQUIRE_APPROVAL`, `executed: false`), and the subsequent human decision generates `evt_B` (`APPROVED` or `REJECTED`, linked via `approval_id` and `request_id`).

## Constraints

- Agents must never be permitted to approve their own pending requests.
- Pending approvals must remain inert if the reviewer never acts.

## Unknowns

- Reviewer identity verification mechanism for V1 (e.g., predefined reviewer role table checked against `reviewer_id` vs. authenticated session token) (`UNKNOWN` — tracked as `OQ-005` in [24-OPEN-QUESTIONS.md](./24-OPEN-QUESTIONS.md)).
- Whether `GET /api/v1/approvals` (to list all pending/resolved approvals for the dashboard queue) should be added to the API contract (`PROPOSED` — tracked as `OQ-004`).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Execution, Security, Permissions, Database, API.
- **Authoritative Sources:** [08-API-CONTRACT.md](./08-API-CONTRACT.md), [09-DATA-MODELS.md](./09-DATA-MODELS.md), and `backend/app/approvals/` + `backend/app/audit/`.
- **How Claims Are Verified:** Verified both directories currently contain only `__init__.py`; approval and audit endpoints are marked `PROPOSED`.
- **Assumptions & Unknowns:** Reviewer identity verification (`OQ-005`) and optional `GET /api/v1/approvals` (`OQ-004`) remain `OPEN`.
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [08-API-CONTRACT.md](./08-API-CONTRACT.md)
- [09-DATA-MODELS.md](./09-DATA-MODELS.md)
- [11-TOOL-EXECUTION-LIFECYCLE.md](./11-TOOL-EXECUTION-LIFECYCLE.md)
- [13-THREAT-MODEL.md](./13-THREAT-MODEL.md)
- [15-SECURITY-TEST-PLAN.md](./15-SECURITY-TEST-PLAN.md)
