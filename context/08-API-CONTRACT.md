# 08 — Shared API Contract

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Defines the shared REST API contract between the AI agent layer, LATCH gateway, approval/audit services, and React frontend. Keeps field names, decision enums, status codes, and semantics strictly consistent across all five developers.

> **Important Status Notice:** Only `GET /health` is currently `VERIFIED` and implemented in `backend/app/main.py`. All `/api/v1/*` endpoints below are **`PROPOSED`** contracts until explicitly reviewed and approved by the project owner. They align verbatim with the initial foundation contract in `docs/api-contract.md`.

## Current Approved Information

- **Base URL (local development, VERIFIED):** `http://127.0.0.1:8000`
- **Content-Type:** `application/json`
- **Implemented Health Endpoint (VERIFIED):**
  - `GET /health` → `200 OK`
  - Response: `{"status": "ok", "service": "latch-backend"}`

---

## Proposed Gateway Execution Endpoint (`PROPOSED`)

### `POST /api/v1/gateway/execute`

#### Request Payload (`PROPOSED`)
```json
{
  "request_id": "req_001",
  "agent_id": "agent_001",
  "employee_id": "employee_001",
  "task_id": "task_001",
  "task_context": {
    "objective": "Summarise my latest emails"
  },
  "tool": "email",
  "action": "read_emails",
  "arguments": {}
}
```

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `request_id` | `string` | Yes | Unique idempotency & correlation key for this tool-call request. |
| `agent_id` | `string` | Yes | Identifier of the proposing AI agent. |
| `employee_id` | `string` | Yes | Identifier of the employee on whose behalf the agent acts. |
| `task_id` | `string` | Yes | Trusted task session identifier. |
| `task_context` | `object` | Yes | Trusted task context (must contain `objective`). |
| `tool` | `string` | Yes | Target tool domain (`email`, `files`, `database`, `payment`). |
| `action` | `string` | Yes | Action name within the tool domain. |
| `arguments` | `object` | Yes | Action arguments (`{}` if none). |

#### Response Payload (`PROPOSED`)
```json
{
  "request_id": "req_001",
  "decision": "ALLOW",
  "reason": "Action is authorised within the employee task scope",
  "executed": true,
  "execution_result": {},
  "approval_id": null,
  "audit_event_id": "evt_001"
}
```

| Field | Type | Nullable | Description |
| --- | --- | --- | --- |
| `request_id` | `string` | No | Echoed request identifier. |
| `decision` | `ALLOW \| BLOCK \| REQUIRE_APPROVAL` | No | Deterministic policy engine outcome. |
| `reason` | `string` | No | Clear human-readable explanation of the decision. |
| `executed` | `boolean` | No | `true` **only** after verified successful tool execution; otherwise `false`. |
| `execution_result` | `object` | Yes | Actual simulated tool output if `executed == true`; `null` otherwise. |
| `approval_id` | `string` | Yes | Pending approval ID if `decision == REQUIRE_APPROVAL`; `null` otherwise. |
| `audit_event_id` | `string` | No | Identifier of the recorded audit event. |

#### Idempotency & Error Handling (`PROPOSED`)
- **Idempotency:** Submitting the same `request_id` twice must not re-execute a state-changing tool; return the prior recorded outcome or `409 Conflict` (exact behaviour to be confirmed in `OQ-011`).
- **Execution Failure on ALLOW:** If policy returns `ALLOW` but the tool adapter raises an error, `executed` must be `false`, `execution_result` must not claim success, and the failure must be recorded in the audit log.
- **Status Codes:** `200 OK` (evaluated decision), `400 Bad Request`, `409 Conflict` (duplicate request_id if rejected), `422 Unprocessable Entity` (Pydantic validation failure), `500 Internal Server Error` (fail-closed, no execution).

---

## Other Planned Endpoints (`PROPOSED` — Not Yet Implemented)

### 1. `POST /api/v1/approvals/{approval_id}/decision`
- **Request:** `{"reviewer_id": "security_admin_001", "decision": "APPROVE" | "REJECT", "comment": "..."}`
- **Response (`200 OK`):** Includes `approval_id`, `request_id`, `status` (`APPROVED` | `REJECTED`), `reviewer_id`, `comment`, `executed`, `execution_result`, `audit_event_id`, `decided_at`.
- **Errors:** `404 Not Found` (unknown `approval_id`), `409 Conflict` (already resolved), `422 Unprocessable Entity`.

### 2. `GET /api/v1/audit/events`
- **Query Params:** Optional `decision`, `agent_id`, `employee_id`, `limit` (default `50`).
- **Response (`200 OK`):** `{"total": <int>, "events": [...]}` containing `audit_event_id`, `request_id`, `agent_id`, `employee_id`, `task_id`, `tool`, `action`, `decision`, `reason`, `executed`, `approval_id`, `timestamp`.

### 3. `GET /api/v1/agents`
- **Response (`200 OK`):** `{"agents": [...]}` with `agent_id`, `name`, `employee_id`, `role`, `allowed_tools`, `status`.

### 4. `GET /api/v1/dashboard/summary`
- **Response (`200 OK`):** Aggregated live counts (`total_requests`, `allowed_count`, `blocked_count`, `pending_approvals_count`, `approved_count`, `rejected_count`, `active_agents_count`, `recent_blocked_reasons`). Never populated with fake numbers.

## Decisions

- **No Silent Contract Changes (APPROVED):** No developer may rename fields, alter enum values, or add breaking requirements without updating this document, `docs/api-contract.md`, and logging the change in [23-DECISIONS-AND-CHANGES.md](./23-DECISIONS-AND-CHANGES.md).

## Constraints

- Do not implement `/api/v1/*` endpoints until the project owner approves moving from context foundation to implementation.

## Unknowns

- Exact duplicate `request_id` idempotency behaviour (return cached result vs. `409 Conflict`) (`OQ-011`).
- Whether an additional endpoint is needed to list pending approvals (`GET /api/v1/approvals`) or trigger demo agent tasks (`POST /api/v1/tasks`) (`OQ-004`).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** API, Data schema, Implementation, Execution.
- **Authoritative Sources:** `backend/app/main.py` (for verified `GET /health`), `docs/api-contract.md`, and `DEC-007` (`PROPOSED`).
- **How Claims Are Verified:** `GET /health` was executed and observed returning `200 OK`; all `/api/v1/*` routes are explicitly marked `PROPOSED` and unimplemented.
- **Assumptions & Unknowns:** Duplicate `request_id` idempotency (`OQ-011`) and optional `GET /api/v1/approvals` / demo trigger endpoints (`OQ-004`) remain `OPEN`.
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [07-GATEWAY-AND-POLICY-SPEC.md](./07-GATEWAY-AND-POLICY-SPEC.md)
- [09-DATA-MODELS.md](./09-DATA-MODELS.md)
- [11-TOOL-EXECUTION-LIFECYCLE.md](./11-TOOL-EXECUTION-LIFECYCLE.md)
- [12-APPROVAL-AND-AUDIT.md](./12-APPROVAL-AND-AUDIT.md)
- [../docs/api-contract.md](../docs/api-contract.md)
