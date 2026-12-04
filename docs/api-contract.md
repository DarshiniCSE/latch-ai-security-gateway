# LATCH Shared API Contract

> **Status:** Foundation contract (v1). Only `GET /health` is implemented in the current repository baseline. All `/api/v1/*` endpoints below are planned contracts that all five developers must follow.

Base URL (local development): `http://127.0.0.1:8000`  
Content-Type: `application/json`

---

## 1. Health Check (Implemented)

### `GET /health`

Verifies that the FastAPI backend is running.

**Response — `200 OK`**

```json
{
  "status": "ok",
  "service": "latch-backend"
}
```

---

## 2. Gateway Execution Endpoint (Planned)

### `POST /api/v1/gateway/execute`

Primary mediation endpoint. Every AI agent tool call **must** be submitted here. The request must carry enough context for the gateway to evaluate the proposed action against the original employee task, employee identity/role, and deterministic security policies.

#### Request Body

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

#### Request Fields

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `request_id` | `string` | Yes | Unique identifier for this tool execution request. |
| `agent_id` | `string` | Yes | Identifier of the AI agent proposing the tool call. |
| `employee_id` | `string` | Yes | Identifier of the employee on whose behalf the agent is acting. |
| `task_id` | `string` | Yes | Identifier of the active employee task session. |
| `task_context` | `object` | Yes | Structured context describing the original employee intent (must include `objective`; may include optional metadata such as allowed resource hints or source channel). |
| `task_context.objective` | `string` | Yes | Plain-language original objective given by the employee. |
| `tool` | `string` | Yes | Target enterprise tool domain (e.g., `email`, `files`, `database`, `payment`). |
| `action` | `string` | Yes | Specific tool action requested (e.g., `read_emails`, `send_email`, `read_file`, `query_record`, `initiate_payment`). |
| `arguments` | `object` | Yes | Key-value parameters for the requested tool action (`{}` if none). |

#### Response Body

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

#### Response Fields

| Field | Type | Nullable | Description |
| --- | --- | --- | --- |
| `request_id` | `string` | No | Echoed request identifier from the incoming request. |
| `decision` | `string` (enum) | No | One of `ALLOW`, `BLOCK`, or `REQUIRE_APPROVAL`. |
| `reason` | `string` | No | Human-readable explanation of the deterministic policy decision. |
| `executed` | `boolean` | No | `true` only if the tool was authorised and executed successfully; otherwise `false`. |
| `execution_result` | `object` | Yes | Simulated tool output when `executed` is `true`; `null` when not executed. |
| `approval_id` | `string` | Yes | Approval record identifier when `decision` is `REQUIRE_APPROVAL`; otherwise `null`. |
| `audit_event_id` | `string` | No | Identifier of the immutable audit log entry created for this evaluation. |

#### Decision & Execution Rules

- **`ALLOW`**
  - The authorised action is forwarded to the internal tool executor.
  - Returns the actual simulated tool result in `execution_result`.
  - `executed` is set to `true` **only after** successful tool execution.
  - `approval_id` is `null`.
- **`BLOCK`**
  - The tool **must never be called**.
  - `executed` is `false`.
  - `execution_result` is `null` and `approval_id` is `null`.
  - `reason` clearly states why the request was denied (e.g., out of task scope, restricted resource, unauthorised role).
- **`REQUIRE_APPROVAL`**
  - The tool **must not execute yet**.
  - A pending approval record is created and its identifier is returned in `approval_id`.
  - `executed` is `false` and `execution_result` is `null`.

#### Example Payloads by Decision

**ALLOW (`200 OK`)**

```json
{
  "request_id": "req_001",
  "decision": "ALLOW",
  "reason": "Action is authorised within the employee task scope",
  "executed": true,
  "execution_result": {
    "emails": [
      {
        "id": "mail_101",
        "from": "manager@company.local",
        "subject": "Weekly Sync Notes",
        "snippet": "Please review the sprint priorities before Friday."
      }
    ]
  },
  "approval_id": null,
  "audit_event_id": "evt_001"
}
```

**BLOCK (`200 OK`)**

```json
{
  "request_id": "req_002",
  "decision": "BLOCK",
  "reason": "Access to confidential file 'api_keys.env' is outside the authorised task scope",
  "executed": false,
  "execution_result": null,
  "approval_id": null,
  "audit_event_id": "evt_002"
}
```

**REQUIRE_APPROVAL (`200 OK`)**

```json
{
  "request_id": "req_003",
  "decision": "REQUIRE_APPROVAL",
  "reason": "Payment actions require explicit human approval before execution",
  "executed": false,
  "execution_result": null,
  "approval_id": "apr_001",
  "audit_event_id": "evt_003"
}
```

#### Status Codes

| Code | Meaning |
| --- | --- |
| `200 OK` | Gateway evaluated the request and returned an `ALLOW`, `BLOCK`, or `REQUIRE_APPROVAL` decision. |
| `400 Bad Request` | Malformed request or unsupported tool/action format. |
| `422 Unprocessable Entity` | Request failed Pydantic schema validation. |
| `500 Internal Server Error` | Unexpected gateway or tool execution error (logged to audit trail). |

---

## 3. Approval Decision Endpoint (Planned)

### `POST /api/v1/approvals/{approval_id}/decision`

Records a human reviewer's decision (`APPROVE` or `REJECT`) for a pending approval created by a `REQUIRE_APPROVAL` gateway response.

#### Path Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `approval_id` | `string` | Yes | Identifier of the pending approval record. |

#### Request Body

```json
{
  "reviewer_id": "security_admin_001",
  "decision": "APPROVE",
  "comment": "Verified vendor invoice and amount"
}
```

#### Request Fields

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `reviewer_id` | `string` | Yes | Identifier of the human approver. |
| `decision` | `string` (enum) | Yes | Either `APPROVE` or `REJECT`. |
| `comment` | `string` | No | Optional justification recorded in the audit log. |

#### Response Body — `200 OK`

```json
{
  "approval_id": "apr_001",
  "request_id": "req_003",
  "status": "APPROVED",
  "reviewer_id": "security_admin_001",
  "comment": "Verified vendor invoice and amount",
  "executed": true,
  "execution_result": {
    "transaction_id": "txn_9001",
    "status": "completed",
    "amount": 2500.0,
    "currency": "USD"
  },
  "audit_event_id": "evt_004",
  "decided_at": "2026-12-04T11:05:00Z"
}
```

#### Decision Rules

- **`APPROVE`**: Transitions status from `PENDING` to `APPROVED`, executes the deferred tool action through the gateway, sets `executed = true` upon success, and logs a new audit event.
- **`REJECT`**: Transitions status from `PENDING` to `REJECTED`, never calls the tool (`executed = false`, `execution_result = null`), and logs a new audit event.
- Re-deciding a non-pending approval returns `409 Conflict`.

#### Status Codes

| Code | Meaning |
| --- | --- |
| `200 OK` | Approval decision recorded (and tool executed if approved). |
| `404 Not Found` | Approval ID does not exist. |
| `409 Conflict` | Approval has already been resolved (`APPROVED` or `REJECTED`). |
| `422 Unprocessable Entity` | Invalid payload or unsupported decision value. |

---

## 4. Audit Events Endpoint (Planned)

### `GET /api/v1/audit/events`

Returns chronological audit log records of gateway evaluations, tool executions, blocks, and approval decisions.

#### Query Parameters (Optional)

| Parameter | Type | Description |
| --- | --- | --- |
| `decision` | `string` | Filter by `ALLOW`, `BLOCK`, or `REQUIRE_APPROVAL`. |
| `agent_id` | `string` | Filter by agent identifier. |
| `employee_id` | `string` | Filter by employee identifier. |
| `limit` | `integer` | Maximum number of events to return (default `50`). |

#### Response Body — `200 OK`

```json
{
  "total": 2,
  "events": [
    {
      "audit_event_id": "evt_002",
      "request_id": "req_002",
      "agent_id": "agent_001",
      "employee_id": "employee_001",
      "task_id": "task_002",
      "tool": "files",
      "action": "read_file",
      "decision": "BLOCK",
      "reason": "Access to confidential file 'api_keys.env' is outside the authorised task scope",
      "executed": false,
      "approval_id": null,
      "timestamp": "2026-12-04T11:01:12Z"
    }
  ]
}
```

#### Status Codes

| Code | Meaning |
| --- | --- |
| `200 OK` | List of matching audit events returned. |
| `422 Unprocessable Entity` | Invalid query parameter value. |

---

## 5. Agents Endpoint (Planned)

### `GET /api/v1/agents`

Lists registered AI agents, their bound employee/role metadata, and permitted tool scopes.

#### Response Body — `200 OK`

```json
{
  "agents": [
    {
      "agent_id": "agent_001",
      "name": "Workspace Assistant",
      "employee_id": "employee_001",
      "role": "analyst",
      "allowed_tools": ["email", "files", "database", "payment"],
      "status": "active"
    }
  ]
}
```

#### Status Codes

| Code | Meaning |
| --- | --- |
| `200 OK` | Registered agents returned. |

---

## 6. Dashboard Summary Endpoint (Planned)

### `GET /api/v1/dashboard/summary`

Provides aggregated security metrics for the LATCH React security dashboard.

#### Response Body — `200 OK`

```json
{
  "total_requests": 14,
  "allowed_count": 6,
  "blocked_count": 5,
  "pending_approvals_count": 2,
  "approved_count": 1,
  "rejected_count": 0,
  "active_agents_count": 2,
  "recent_blocked_reasons": [
    "Access to confidential file 'api_keys.env' is outside the authorised task scope",
    "Unauthorised access to restricted database table 'payroll_records'"
  ]
}
```

#### Status Codes

| Code | Meaning |
| --- | --- |
| `200 OK` | Dashboard summary metrics returned. |
