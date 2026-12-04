# 04 — System Architecture

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Defines the end-to-end LATCH system architecture, component responsibilities, strict enforcement boundary, and bypass risk analysis.

## Current Approved Information

### End-to-End Request Flow (APPROVED)

```text
Employee
  → AI Agent (LLM with tool calling)
  → Tool-call proposal
  → LATCH Gateway (POST /api/v1/gateway/execute)
  → Identity & Permission Validation
  → Task-Scope Validation
  → Argument & Destination Inspection
  → Deterministic Policy Evaluation
  → Decision: ALLOW | BLOCK | REQUIRE_APPROVAL
  → Tool Execution (ONLY if authorised)
  → Audit Event (SQLite)
```

### Mandatory Architectural Principles (APPROVED)

1. Agents cannot directly execute connected tools.
2. All tool execution passes through the LATCH gateway.
3. The original employee task is established by trusted application context, not invented by the agent.
4. Tool permissions and task scope are independently validated.
5. Tool arguments and external destinations are inspected.
6. LLM classification may provide supplementary signals, but cannot be the sole security authority.
7. `ALLOW` does not mean the tool succeeded; execution success must be separately verified.
8. `BLOCK` means the tool was not invoked.
9. `REQUIRE_APPROVAL` means execution remains pending until an authorised human approves.
10. All decisions and execution outcomes must be auditable.
11. Security failure must fail closed.

### Component Distinction (APPROVED)

| Component | Module Path | Responsibility | Authority |
| --- | --- | --- | --- |
| **AI Agent** | `backend/app/agent/` | Interprets employee prompt via LLM tool calling; proposes tool calls to the gateway. | Untrusted proposer; zero direct tool access. |
| **LATCH Gateway** | `backend/app/gateway/` | Single interception point; orchestrates identity, permission, task-scope, and argument checks; invokes policy engine and authorised tool execution. | Enforcement boundary. |
| **Policy Engine** | `backend/app/policies/` | Deterministic rule evaluation producing `ALLOW`, `BLOCK`, or `REQUIRE_APPROVAL` with explicit reason codes. | Authoritative decision engine. |
| **Tool Adapters** | `backend/app/tools/` | Stateful simulated enterprise sandboxes (Email, File Storage, Database, Payment). | Private execution layer; callable only via gateway/approval executor. |
| **Approval Service** | `backend/app/approvals/` | Persists pending approvals, validates human `APPROVE`/`REJECT` decisions, and triggers deferred execution via gateway on `APPROVE`. | Human-in-the-loop gate. |
| **Audit & Storage** | `backend/app/audit/`, `backend/app/models/` | SQLite persistence for audit events, approvals, agent/employee metadata, and task sessions. | System of record. |
| **Frontend Dashboard** | `frontend/src/` | React + TypeScript + Vite UI for security visibility, audit timelines, and approval actions. | Presentation & reviewer interface. |

### Enforcement Boundary & Bypass Risks (APPROVED ANALYSIS)

#### True Enforcement Boundary
The enforcement boundary sits at the **Gateway → Tool Adapter** interface inside the backend:
- The Agent layer communicates with the Gateway over the defined execution interface (`POST /api/v1/gateway/execute` or an internal gateway service wrapper that enforces the exact same schema and pipeline — see `OQ-006`).
- Tool adapters do not expose public HTTP routes.

#### Identified Bypass Risks & Controls
1. **Direct Python Import Bypass:** In a single-process Python monolith, `backend/app/agent/` could technically import `backend/app/tools/` by mistake.
   - *Mitigation (PROPOSED):* Enforce module-boundary code review, static import check in `tests/` verifying `backend/app/agent/` never imports `backend/app/tools/`, and require an internal gateway execution token/context object on tool dispatchers.
2. **Task-Context Spoofing by Agent:** If the agent were allowed to construct or mutate `task_context.objective`, prompt injection could rewrite the objective to justify malicious actions.
   - *Mitigation (APPROVED):* Trusted application layer creates and stores the immutable `task_id` + `task_context` when the employee submits a request; the gateway resolves or verifies `task_context` against trusted session state rather than blindly trusting agent-supplied text.
3. **Approval Replay / Self-Approval:** An agent attempting to call `POST /api/v1/approvals/{approval_id}/decision` directly.
   - *Mitigation (PROPOSED):* Separate reviewer identity/role validation on the approval decision endpoint and strict single-use state transition (`PENDING` → `APPROVED` | `REJECTED`).
4. **Policy Engine Exception Fall-Through:** An unhandled exception in rule evaluation accidentally allowing execution.
   - *Mitigation (APPROVED):* Wrap evaluation in fail-closed error handling; any error blocks execution and writes an audit event.

## Decisions

- **Single Backend Service (VERIFIED):** FastAPI monolith in `backend/app/` with strict internal package boundaries (`agent`, `gateway`, `policies`, `tools`, `approvals`, `audit`, `models`, `schemas`).
- **SQLite Storage (APPROVED):** Local SQLite database for hackathon simplicity and zero external infrastructure setup.

## Constraints

- No external microservices, message brokers, or third-party cloud IAM services in V1.
- Architecture changes affecting shared boundaries require project-owner approval and an entry in [23-DECISIONS-AND-CHANGES.md](./23-DECISIONS-AND-CHANGES.md).

## Unknowns

- Whether the agent calls `POST /api/v1/gateway/execute` over local HTTP (`httpx`) or via an in-process gateway client sharing the exact same FastAPI/Pydantic pipeline (`PROPOSED` — tracked as `OQ-006` in [24-OPEN-QUESTIONS.md](./24-OPEN-QUESTIONS.md)).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Architecture, Security, Permissions, Execution, Integration.
- **Authoritative Sources:** Approved architectural principles (`DEC-004`), inspected repository structure (`backend/app/*`, `frontend/src/*`), and [29-REAL-WORLD-ENTERPRISE-DEPLOYMENT.md](./29-REAL-WORLD-ENTERPRISE-DEPLOYMENT.md).
- **How Claims Are Verified:** Directory structure is `VERIFIED`; bypass mitigations and orchestrator transport are explicitly labelled `PROPOSED` until implemented and tested (`SEC-11`, `SEC-12`).
- **Assumptions & Unknowns:** Agent-to-gateway transport (`OQ-006`) remains `OPEN`.
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [03-PRODUCT-REQUIREMENTS.md](./03-PRODUCT-REQUIREMENTS.md)
- [05-TEAM-OWNERSHIP.md](./05-TEAM-OWNERSHIP.md)
- [07-GATEWAY-AND-POLICY-SPEC.md](./07-GATEWAY-AND-POLICY-SPEC.md)
- [08-API-CONTRACT.md](./08-API-CONTRACT.md)
- [10-AGENT-ORCHESTRATION.md](./10-AGENT-ORCHESTRATION.md)
- [13-THREAT-MODEL.md](./13-THREAT-MODEL.md)
