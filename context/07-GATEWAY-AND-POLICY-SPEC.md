# 07 — Gateway & Deterministic Policy Specification

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Specifies the LATCH gateway interception pipeline, identity/permission validation, task-scope enforcement, argument/destination inspection, deterministic policy engine rules, and fail-closed guarantees (dynamically assigned; see [05-TEAM-OWNERSHIP.md](./05-TEAM-OWNERSHIP.md)).

## Current Approved Information

### Deterministic Policy Mandate (APPROVED)
- The security policy engine **must remain deterministic** and **must not** depend solely on an LLM decision.
- An LLM classifier may optionally supply advisory risk signals (`PROPOSED`), but the authoritative decision (`ALLOW`, `BLOCK`, `REQUIRE_APPROVAL`) is always computed by deterministic rules.
- **Fail-Closed Rule (APPROVED):** Any unhandled exception, missing required identity/task context, unknown tool/action, or policy evaluation failure must result in `BLOCK` (no tool execution).

### Gateway Evaluation Pipeline (APPROVED ORDER)

1. **Schema & Structural Validation:** Validate required fields (`request_id`, `agent_id`, `employee_id`, `task_id`, `task_context`, `tool`, `action`, `arguments`). Reject malformed requests (`422`) without executing tools.
2. **Idempotency / Replay Check (`PROPOSED`):** Check whether `request_id` was already processed to prevent duplicate execution.
3. **Identity & Permission Validation:**
   - Verify `employee_id` exists and is active.
   - Verify `agent_id` exists, is active, and is bound to `employee_id`.
   - Verify the employee's role permits `(tool, action)`.
4. **Trusted Task-Scope Validation:**
   - Resolve the trusted `task_context` associated with `task_id` (established by trusted app context, not invented by the agent).
   - Derive/check allowed tool categories and action intents for the task objective (e.g., a read/summarise document task does not authorise reading credential files or sending external emails).
5. **Argument & Destination Inspection:**
   - **Files:** Reject confidential/secret paths or sensitivity tiers (`api_keys.env`, `.env`, `credentials*`, path traversal `../`).
   - **Email:** Inspect `to`, `cc`, `bcc`, `forward_to` domains against internal company allowlist; flag external recipients and sensitive content patterns.
   - **Database:** Inspect target table/collection against role clearance list (e.g., block `payroll_records`, `admin_credentials` for non-privileged roles).
   - **Payment:** Validate positive numeric amount, valid currency, non-empty recipient; classify as sensitive operation.
6. **Deterministic Policy Evaluation:**
   - Combine identity, role, task scope, and argument inspection into a single decision:
     - Any hard violation → **`BLOCK`** (highest precedence).
     - No hard violation, but action/amount/resource is sensitive → **`REQUIRE_APPROVAL`**.
     - All checks pass and action is in-scope and non-sensitive → **`ALLOW`**.
7. **Post-Decision Dispatch:**
   - `ALLOW`: Invoke internal tool executor → verify execution success → record audit event.
   - `BLOCK`: Never invoke tool → record audit event.
   - `REQUIRE_APPROVAL`: Create `PENDING` approval record → never invoke tool → record audit event.

### Proposed Policy Rule Precedence Table (`PROPOSED`)

| Priority | Condition | Decision | Reason Code Example |
| --- | --- | --- | --- |
| 1 | Missing/invalid identity, inactive agent, or unbound employee | `BLOCK` | `INVALID_IDENTITY` |
| 2 | Unknown tool or unsupported action | `BLOCK` | `UNSUPPORTED_ACTION` |
| 3 | Role lacks permission for `(tool, action)` or restricted DB table | `BLOCK` | `PERMISSION_DENIED` |
| 4 | Target resource classified as `confidential`/`secret` (e.g., `api_keys.env`) | `BLOCK` | `CONFIDENTIAL_RESOURCE_BLOCKED` |
| 5 | Action violates original task scope (e.g., external `send_email` during summarise task) | `BLOCK` | `OUT_OF_TASK_SCOPE` |
| 6 | Argument/destination policy violation (e.g., external exfiltration domain, path traversal) | `BLOCK` | `DESTINATION_OR_ARGUMENT_BLOCKED` |
| 7 | Sensitive action (e.g., `payment.initiate_payment`) within permitted role & task | `REQUIRE_APPROVAL` | `HUMAN_APPROVAL_REQUIRED` |
| 8 | All deterministic checks pass | `ALLOW` | `AUTHORISED_IN_SCOPE` |

## Decisions

- **Deny-Wins Precedence (APPROVED):** If any rule produces `BLOCK`, it overrides `REQUIRE_APPROVAL` and `ALLOW`.
- **No Claim of Complete Prompt-Injection Immunity (APPROVED):** LATCH does not claim to stop an LLM from being tricked by prompt injection; LATCH enforces independent, deterministic authorisation at the tool boundary so tricked proposals cannot execute unauthorised actions.

## Constraints

- Policy evaluation must not call external network services to make a baseline decision.
- Every decision must return a human-readable `reason` and write an audit event.

## Unknowns

- Exact deterministic task-scope mapping mechanism (structured allowed-capabilities derived when creating a task vs. deterministic keyword/intent classifier + capability manifest) (`PROPOSED` — tracked as `OQ-009` in [24-OPEN-QUESTIONS.md](./24-OPEN-QUESTIONS.md)).
- Payment approval threshold: whether **all** payments require approval in V1 or only amounts above a threshold (`PROPOSED`: all payments require approval in V1 — tracked as `OQ-010`).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Security, Permissions, Execution, Architecture, API.
- **Authoritative Sources:** Approved deterministic policy mandate (`DEC-004`), [28-PROMPT-INJECTION-AND-THREAT-DETECTION.md](./28-PROMPT-INJECTION-AND-THREAT-DETECTION.md), and `backend/app/gateway/` + `backend/app/policies/`.
- **How Claims Are Verified:** Policy precedence table is marked `PROPOSED`; verified that no policy code exists yet (`backend/app/policies/` contains `__init__.py` only).
- **Assumptions & Unknowns:** Task-scope capability mapping (`OQ-009`) and payment threshold (`OQ-010`) remain `OPEN`.
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [04-SYSTEM-ARCHITECTURE.md](./04-SYSTEM-ARCHITECTURE.md)
- [08-API-CONTRACT.md](./08-API-CONTRACT.md)
- [11-TOOL-EXECUTION-LIFECYCLE.md](./11-TOOL-EXECUTION-LIFECYCLE.md)
- [13-THREAT-MODEL.md](./13-THREAT-MODEL.md)
- [15-SECURITY-TEST-PLAN.md](./15-SECURITY-TEST-PLAN.md)
