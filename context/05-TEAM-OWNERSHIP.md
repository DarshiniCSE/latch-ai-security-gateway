# 05 — Team Collaboration and Dynamic Task Assignment

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Defines how LATCH's five developers collaborate dynamically across all technical areas without permanent exclusive module ownership, while maintaining crisp shared interfaces, clean integration boundaries, and zero duplicate core modules.

## Current Approved Information

### Team Roster (APPROVED)
Five developers collaborating concurrently on `main`: **Asvand**, **Aravind**, **Darshini**, **Karnika**, and **Lakshana**.

### Dynamic Assignment Model (APPROVED — `DEC-008`)

> **Updated Policy:** LATCH does **not** enforce permanent exclusive ownership of frontend, backend, security, tools, or testing modules. **Any of the five developers can work on any technical area.**

Tasks are assigned dynamically based on:
1. **Current tasks & project priorities** (unblocking the critical path first).
2. **Developer availability** during hackathon sprints.
3. **Relevant skills & familiarity** for the specific task.
4. **Upstream/downstream dependencies** (e.g., schemas and DB models before dependent endpoints).
5. **Parallel development opportunities** (ensuring multiple people can build concurrently against the shared API contract).
6. **Integration requirements** (pairing across boundaries when wiring agent ↔ gateway ↔ tools ↔ frontend).

### Core Technical Workstreams (Shared, Dynamically Assigned)

| Workstream | Primary Directories / Modules | Coordination Focus |
| --- | --- | --- |
| **Agent Orchestration & Integration** | `backend/app/agent/`, `backend/app/main.py` | Trusted task context creation, LLM tool calling, gateway client wiring, router registration. |
| **Gateway & Deterministic Policy Engine** | `backend/app/gateway/`, `backend/app/policies/` | Interception boundary, identity & permission validation, task-scope checks, deterministic `ALLOW`/`BLOCK`/`REQUIRE_APPROVAL`. |
| **Simulated Enterprise Tool Sandboxes** | `backend/app/tools/` | Stateful Email, File Storage, Company Database, and Payment sandboxes; internal tool registry. |
| **Approvals, Audit & Persistence** | `backend/app/approvals/`, `backend/app/audit/`, `backend/app/models/` | SQLite models, pending/resolved approval lifecycle, append-only audit log. |
| **Shared Schemas & Contracts** | `backend/app/schemas/`, `context/08-API-CONTRACT.md`, `context/09-DATA-MODELS.md` | Single source of truth for Pydantic request/response DTOs. |
| **Frontend Security Dashboard** | `frontend/src/`, `frontend/index.html` | React + TypeScript + Vite light-theme-first UI, live summary, approval actions, audit timeline. |
| **Attack Scenarios & Security Validation** | `tests/`, `context/dataset/` | Prompt-injection fixtures, bypass tests (`SEC-11`), fail-closed tests (`SEC-12`), end-to-end validation. |

### Shared Interfaces & Integration Points (APPROVED)

| Integration Boundary | Contract / Interface | Coordination Requirement |
| --- | --- | --- |
| Agent Orchestrator → Gateway | `POST /api/v1/gateway/execute` ([08-API-CONTRACT.md](./08-API-CONTRACT.md)) | Must carry trusted `task_id`, `task_context`, `employee_id`, `agent_id`. |
| Gateway → Tool Sandboxes | Internal `ToolRegistry.execute(tool, action, arguments, auth_context)` (`PROPOSED`) | Tools expose zero public HTTP routes; callable only via gateway/approval executor. |
| Gateway → Approvals & Audit | Internal `ApprovalService.create_pending(...)` & `AuditService.record_event(...)` (`PROPOSED`) | Every evaluation path (including errors) writes an audit event. |
| Approvals → Gateway / Tools | Deferred execution callback upon human `APPROVE` (`PROPOSED`) | Executes exact stored action at most once (`409` on replay). |
| Backend → Frontend | REST API endpoints in [08-API-CONTRACT.md](./08-API-CONTRACT.md) | Zero breaking payload changes without updating contract and notifying active frontend contributor(s). |

### Coordination & Review Rules (APPROVED)

1. **No Duplicate Core Modules:** Never create a second database layer, competing schema file, or duplicate policy checker; claim and announce active tasks before editing shared files.
2. **Contract-First Integration:** All cross-module work adheres strictly to [08-API-CONTRACT.md](./08-API-CONTRACT.md) and [09-DATA-MODELS.md](./09-DATA-MODELS.md).
3. **Cross-Review on Critical Boundaries (`PROPOSED`):**
   - Changes to `backend/app/schemas/` or `context/08-API-CONTRACT.md` are reviewed by at least one other developer working on a consuming module.
   - Changes to `backend/app/gateway/` or `backend/app/policies/` are cross-checked against [15-SECURITY-TEST-PLAN.md](./15-SECURITY-TEST-PLAN.md).
   - Changes to `frontend/src/` are checked against [17-FRONTEND-DESIGN-SYSTEM.md](./17-FRONTEND-DESIGN-SYSTEM.md) and [18-AI-SLOP-AVOIDANCE-500.md](./18-AI-SLOP-AVOIDANCE-500.md).

## Decisions

- **DEC-008 (APPROVED):** Replaced permanent exclusive technical ownership with dynamic task assignment across all five developers.
- **No Duplicate Core Modules (APPROVED):** Shared interfaces and single-source modules prevent parallel collisions on `main`.

## Constraints

- Always pull `main`, check `git status`, and coordinate with teammates before editing shared files (`backend/app/main.py`, `backend/app/schemas/`, `backend/app/models/`).
- Note: The earlier foundation file `docs/task-assignments.md` still reflects the initial static split; see `OQ-012` regarding keeping or retiring `docs/`.

## Unknowns

- Whether `docs/task-assignments.md` should be updated to match `DEC-008` or deprecated in favour of `context/05-TEAM-OWNERSHIP.md` (`OQ-012`).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Documentation, Architecture, API, Implementation.
- **Authoritative Sources:** Explicit user approval in conversation (`DEC-008`), [21-DEVELOPMENT-WORKFLOW.md](./21-DEVELOPMENT-WORKFLOW.md), and [23-DECISIONS-AND-CHANGES.md](./23-DECISIONS-AND-CHANGES.md).
- **How Claims Are Verified:** Verified against current directory structure (`backend/app/*`, `frontend/src/*`, `tests/`) and `DEC-008`.
- **Assumptions & Unknowns:** Exact disposition of legacy `docs/task-assignments.md` (`OQ-012`).
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [04-SYSTEM-ARCHITECTURE.md](./04-SYSTEM-ARCHITECTURE.md)
- [08-API-CONTRACT.md](./08-API-CONTRACT.md)
- [21-DEVELOPMENT-WORKFLOW.md](./21-DEVELOPMENT-WORKFLOW.md)
- [22-IMPLEMENTATION-STATUS.md](./22-IMPLEMENTATION-STATUS.md)
- [23-DECISIONS-AND-CHANGES.md](./23-DECISIONS-AND-CHANGES.md)
