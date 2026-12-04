# 09 — Data Models

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Defines the proposed core domain entities, Pydantic schemas (`backend/app/schemas/`), and SQLite persistence models (`backend/app/models/`) required by LATCH V1.

> **Status Notice:** All schemas and SQLite tables below are **`PROPOSED`** and not yet implemented in code (verified: `backend/app/models/` and `backend/app/schemas/` currently contain only `__init__.py`).

## Current Approved Information

- **Storage Technology (APPROVED):** SQLite (local file configured via `DATABASE_URL=sqlite:///./latch.db` in `.env.example`).
- **Validation Layer (APPROVED):** Pydantic v2 (`pydantic>=2.9.0,<3.0.0`, installed `2.14.4` — `VERIFIED`).

## Proposed Core Entities (`PROPOSED`)

### 1. Employee Identity (`employees`)
- `employee_id` (`string`, PK)
- `name` (`string`)
- `email` (`string`)
- `role` (`string`, e.g., `analyst`, `finance_manager`, `security_admin`)
- `department` (`string`)
- `active` (`boolean`)

### 2. Agent Identity (`agents`)
- `agent_id` (`string`, PK)
- `name` (`string`)
- `employee_id` (`string`, FK → `employees.employee_id`)
- `allowed_tools` (`JSON list[string]`, e.g., `["email", "files", "database", "payment"]`)
- `status` (`string`: `active` | `suspended`)

### 3. Trusted Task Context (`tasks`)
- `task_id` (`string`, PK)
- `employee_id` (`string`, FK)
- `agent_id` (`string`, FK)
- `objective` (`string` — immutable original employee request)
- `allowed_scopes` (`JSON list[string]` — trusted capabilities derived at task creation)
- `created_at` (`ISO-8601 UTC timestamp`)

### 4. Tool Registry Entry (in-memory/code registry in `backend/app/tools/`)
- `tool` (`string`: `email` | `files` | `database` | `payment`)
- `action` (`string`)
- `description` (`string`)
- `sensitivity` (`low` | `medium` | `high` | `critical`)
- `requires_approval` (`boolean`)
- `argument_schema` (`dict`)

### 5. Permissions & Policy Rules (`backend/app/policies/`)
- Role-to-(tool, action) allowlists.
- Resource sensitivity rules (e.g., confidential files, restricted DB tables).
- External destination allowlists (internal company email domain vs. external domains).
- Task-scope compatibility rules.

### 6. Tool Execution Request (`GatewayExecuteRequest` Pydantic Schema)
- Mirrors `POST /api/v1/gateway/execute` in [08-API-CONTRACT.md](./08-API-CONTRACT.md): `request_id`, `agent_id`, `employee_id`, `task_id`, `task_context`, `tool`, `action`, `arguments`.

### 7. Gateway Decision Response (`GatewayExecuteResponse` Pydantic Schema)
- Mirrors response contract: `request_id`, `decision` (`ALLOW` | `BLOCK` | `REQUIRE_APPROVAL`), `reason`, `executed`, `execution_result`, `approval_id`, `audit_event_id`.

### 8. Tool Execution Result (`ToolExecutionResult` internal DTO)
- `tool` (`string`), `action` (`string`), `succeeded` (`boolean`), `data` (`dict | null`), `error` (`string | null`), `executed_at` (`ISO-8601 UTC timestamp`).

### 9. Approval Request & Decision (`approvals`)
- `approval_id` (`string`, PK)
- `request_id` (`string`, unique)
- `agent_id` (`string`)
- `employee_id` (`string`)
- `task_id` (`string`)
- `tool` (`string`)
- `action` (`string`)
- `arguments_json` (`JSON`)
- `reason` (`string`)
- `status` (`PENDING` | `APPROVED` | `REJECTED`)
- `reviewer_id` (`string | null`)
- `comment` (`string | null`)
- `execution_result_json` (`JSON | null`)
- `created_at` (`ISO-8601 UTC timestamp`)
- `decided_at` (`ISO-8601 UTC timestamp | null`)

### 10. Audit Event (`audit_events`)
- `audit_event_id` (`string`, PK)
- `request_id` (`string`)
- `agent_id` (`string`)
- `employee_id` (`string`)
- `task_id` (`string`)
- `tool` (`string`)
- `action` (`string`)
- `arguments_redacted_json` (`JSON` — secrets/sensitive values redacted before storage)
- `decision` (`ALLOW` | `BLOCK` | `REQUIRE_APPROVAL` | `APPROVED` | `REJECTED`)
- `reason` (`string`)
- `executed` (`boolean`)
- `approval_id` (`string | null`)
- `timestamp` (`ISO-8601 UTC timestamp`)

## Decisions

- **Append-Only Audit Model (APPROVED):** Audit events are append-only; never update or delete existing audit rows.
- **No Raw Secrets in Audit Logs (APPROVED):** Sensitive values must never be written verbatim into audit records or logs.

## Constraints

- Field names must match [08-API-CONTRACT.md](./08-API-CONTRACT.md) verbatim; do not introduce conflicting aliases.
- Do not claim any table or schema exists in code until implemented and verified.

## Unknowns

- Choice of SQLite access layer: raw Python `sqlite3` vs. `SQLAlchemy` (not yet installed; installing a new dependency requires approval — tracked as `OQ-007` in [24-OPEN-QUESTIONS.md](./24-OPEN-QUESTIONS.md)).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Data schema, Database, API, Implementation.
- **Authoritative Sources:** [08-API-CONTRACT.md](./08-API-CONTRACT.md), [dataset/DATASET-SCHEMA-PLAN.md](./dataset/DATASET-SCHEMA-PLAN.md), and `backend/app/models/` + `backend/app/schemas/` (currently `__init__.py` only — `VERIFIED`).
- **How Claims Are Verified:** All schemas and SQLite tables are explicitly labelled `PROPOSED`; Pydantic `2.14.4` installation is `VERIFIED` in `backend/.venv`.
- **Assumptions & Unknowns:** Choice of `sqlite3` vs. `SQLAlchemy` (`OQ-007`) remains `OPEN`.
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [08-API-CONTRACT.md](./08-API-CONTRACT.md)
- [11-TOOL-EXECUTION-LIFECYCLE.md](./11-TOOL-EXECUTION-LIFECYCLE.md)
- [12-APPROVAL-AND-AUDIT.md](./12-APPROVAL-AND-AUDIT.md)
- [20-TECH-STACK-AND-DEPENDENCIES.md](./20-TECH-STACK-AND-DEPENDENCIES.md)
