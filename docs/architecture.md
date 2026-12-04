# LATCH System Architecture

## 1. Overview

**LATCH** is an AI Security Gateway that sits between enterprise AI agents and internal enterprise tools (email, file storage, database, and payments). Its goal is to prevent prompt injection, privilege escalation, data exfiltration, and unauthorised sensitive actions by enforcing deterministic security controls on every proposed tool call.

## 2. Non-Bypassable Request Flow

Every tool invocation proposed by an AI agent must traverse the LATCH Gateway:

```text
Employee
  → AI Agent
  → LATCH Gateway (POST /api/v1/gateway/execute)
  → Identity and Permission Validation
  → Task Scope Validation
  → Deterministic Policy Engine
  → Decision: ALLOW | BLOCK | REQUIRE_APPROVAL
  → Tool Execution (ONLY when authorised)
  → Audit Log (SQLite)
```

### Strict Non-Bypass Guarantee

> **Architectural Invariant:** AI agents **cannot** call enterprise tools directly.

- Tool executors (`backend/app/tools/`) are private internal modules invoked **only** by the gateway or approval completion handler after a valid `ALLOW` or human-approved decision.
- The agent orchestration layer (`backend/app/agent/`) has no direct references, credentials, or callable handles to the underlying email, file storage, database, or payment sandboxes.
- Its sole execution interface is `POST /api/v1/gateway/execute` defined in [`docs/api-contract.md`](./api-contract.md).

## 3. Core Components

### 3.1 AI Agent Layer (`backend/app/agent/`)
- Accepts an employee's natural-language request and initiates a task session (`task_id`, `task_context`).
- Uses an LLM API with function/tool calling to propose tool actions.
- Translates proposed tool calls into structured gateway requests and returns the final safe response to the employee.

### 3.2 LATCH Gateway (`backend/app/gateway/`)
- Single interception point for all agent tool calls.
- **Identity and Permission Validation:** Verifies that `agent_id` and `employee_id` are valid and checks baseline role-based permissions for the requested `tool` and `action`.
- **Task Scope Validation:** Compares the requested `tool`, `action`, and `arguments` against the original `task_context.objective` so that injected instructions in untrusted content (such as emails or documents) cannot pivot the agent into unrelated actions.

### 3.3 Deterministic Policy Engine (`backend/app/policies/`)
- Evaluates structured rules deterministically — **never relies solely on an LLM decision**.
- Produces one of three explicit outcomes:
  - `ALLOW`: Permitted by identity, role, task scope, and policy rules.
  - `BLOCK`: Violates permissions, resource sensitivity rules, or task scope. Tool is never called.
  - `REQUIRE_APPROVAL`: Sensitive or high-impact operation (e.g., payments) that requires human sign-off before execution.

### 3.4 Approval Workflow (`backend/app/approvals/`)
- Persists pending approvals in SQLite whenever the policy engine returns `REQUIRE_APPROVAL`.
- Exposes human review decisions (`APPROVE` / `REJECT`) via `POST /api/v1/approvals/{approval_id}/decision`.
- Only triggers tool execution if a human explicitly approves the pending request.

### 3.5 Simulated Enterprise Tools (`backend/app/tools/`)
- Sandboxed implementations of enterprise systems for safe demonstration and testing:
  - Email sandbox (`read_emails`, `send_email`)
  - File storage sandbox (public/normal documents vs. confidential files like `api_keys.env`)
  - Database sandbox (standard vs. restricted records)
  - Payment sandbox (sensitive financial transfers)

### 3.6 Audit Logging & Persistence (`backend/app/audit/`, `backend/app/models/`)
- Every gateway evaluation, block, approval creation, human decision, and tool execution writes an immutable record to SQLite.
- Feeds the security dashboard and incident inspection views.

### 3.7 Security Dashboard Frontend (`frontend/src/`)
- React + TypeScript + Vite web application.
- Consumes the backend REST API to display live security summaries, audit event timelines, registered agents, and pending human approvals.

## 4. Module Layout

```text
backend/app/
├── main.py          # FastAPI entrypoint and router registration
├── agent/           # LLM tool-calling orchestration and gateway client
├── gateway/         # Interception, identity checks, task scope validation
├── policies/        # Deterministic rule engine (ALLOW / BLOCK / REQUIRE_APPROVAL)
├── tools/           # Sandboxed enterprise tools (email, files, database, payment)
├── approvals/       # Pending approval lifecycle and human decision handling
├── audit/           # Audit event creation and query services
├── models/          # SQLite schema and persistence models
└── schemas/         # Pydantic DTOs matching docs/api-contract.md
```
