# LATCH Team Task Assignments

All five developers work in parallel on isolated modules and integrate strictly through the shared API contract defined in [`docs/api-contract.md`](./api-contract.md).

## Ownership Matrix

| Developer | Primary Responsibility | Owned Directories / Modules |
| --- | --- | --- |
| **Asvand** | Agent orchestration, agent-to-gateway integration, overall integration | `backend/app/agent/`, `backend/app/main.py` (router wiring), `backend/app/schemas/` (shared contract alignment) |
| **Aravind** | Gateway interception, identity & permission validation, deterministic policy engine | `backend/app/gateway/`, `backend/app/policies/` |
| **Darshini** | React frontend, security dashboard, event and approval visualisation | `frontend/src/` (`components/`, `pages/`, `services/`, `hooks/`, `types/`, `styles/`) |
| **Karnika** | Simulated enterprise tools (email, file storage, database, payment sandbox) | `backend/app/tools/` |
| **Lakshana** | Approval workflow, audit logging, attack scenarios, security validation and tests | `backend/app/approvals/`, `backend/app/audit/`, `backend/app/models/`, `tests/` |

---

## Detailed Responsibilities

### Asvand — Agent Orchestration & Integration
- Implement the AI agent runner using an LLM API with function/tool calling.
- Ensure every proposed tool call is routed through `POST /api/v1/gateway/execute` with full `request_id`, `agent_id`, `employee_id`, `task_id`, and `task_context`.
- Handle `ALLOW`, `BLOCK`, and `REQUIRE_APPROVAL` gateway responses cleanly in the agent loop.
- Coordinate end-to-end integration across all backend routers and the frontend.

### Aravind — Gateway & Deterministic Policy Engine
- Build the gateway interception pipeline (`POST /api/v1/gateway/execute`).
- Implement identity and role-based permission validation for employees and agents.
- Implement task-scope validation against `task_context.objective`.
- Implement the deterministic policy engine returning `ALLOW`, `BLOCK`, or `REQUIRE_APPROVAL` without relying solely on LLM judgement.

### Darshini — Frontend & Security Dashboard
- Build the React + TypeScript + Vite security dashboard in `frontend/src/`.
- Consume `GET /api/v1/dashboard/summary`, `GET /api/v1/audit/events`, `GET /api/v1/agents`, and `POST /api/v1/approvals/{approval_id}/decision`.
- Visualise allowed vs. blocked actions, audit event logs, and interactive human approval workflows.

### Karnika — Simulated Enterprise Tools
- Build isolated, deterministic enterprise tool sandboxes under `backend/app/tools/`:
  - **Email sandbox:** inbox reading and outbound email sending.
  - **File storage sandbox:** regular workspace files (e.g., feedback document with prompt injection payload) and confidential files (e.g., `api_keys.env`).
  - **Database sandbox:** permitted records and restricted tables/records.
  - **Payment sandbox:** simulated payment initiation.
- Expose a clean internal tool registry callable **only** by the gateway/approval executor.

### Lakshana — Approvals, Audit Logging & Security Validation
- Implement SQLite persistence models (`backend/app/models/`).
- Implement the human-in-the-loop approval workflow (`POST /api/v1/approvals/{approval_id}/decision`).
- Implement audit logging (`backend/app/audit/`) and `GET /api/v1/audit/events`.
- Design attack scenarios (prompt injection, data exfiltration, unauthorised DB access, sensitive payment) and write automated security validation tests in `tests/`.

---

## Collaboration Rules

1. **Follow `docs/api-contract.md`:** Do not change field names, enum values (`ALLOW`, `BLOCK`, `REQUIRE_APPROVAL`), or endpoint paths without team agreement and updating the contract first.
2. **Respect module boundaries:** Avoid editing another developer's module directly; communicate through typed Pydantic schemas and clean Python interfaces.
3. **Never bypass the gateway:** No agent or test should invoke enterprise tools directly to simulate normal agent execution.
