# 04 — Master System Architecture & Implementation Blueprint

**Last Updated:** 2026-12-04  
**Status:** DRAFT — REQUIRES PROJECT-OWNER APPROVAL  
**Project:** LATCH — AI Agent Security Gateway | **Team:** THE LINEAR (`COC-020`) | **Track:** `PS-CYB-02` (Clash of Commits 2026)

## Purpose

Serves as the canonical Master Architecture & Implementation Blueprint for LATCH. Preserves all approved security invariants while expanding the architecture to support the **12-application browser-based Virtual Employee Desktop**, **multi-tenant organisation isolation**, **custom RBAC + temporary delegation**, **Gemini + deterministic mock-agent provider abstraction**, and **stateful action lifecycles** specified in Prompt 0.

---

## 1. Existing Repository Audit (`VERIFIED` at commit `2df63a7`)

- **Branch & Sync (`VERIFIED`):** `main`, fast-forward synced with `origin/main` at `2df63a7` (`feat: add comprehensive synthetic LATCH security dataset`), clean working tree prior to this architecture update.
- **Runtime Stack (`VERIFIED`):**
  - Backend: Python `3.14.6` (`backend/.venv`), FastAPI `0.165.1`, Uvicorn `0.55.0`, Pydantic `2.14.4` (`backend/requirements.txt`).
  - Frontend: Node `v25.9.0`, npm `11.12.1`, React `^19.0.0`, TypeScript `~5.8.0`, Vite `^6.2.0` (`frontend/package.json`, 0 vulnerabilities).
- **Working Code (`VERIFIED`):** Only `GET /health` in `backend/app/main.py` (`{"status": "ok", "service": "latch-backend"}`) and the minimal Vite React shell in `frontend/src/App.tsx`. All other `backend/app/*` packages and `tests/` contain `__init__.py` only.

## 2. Current Implementation & Documentation Inventory (`VERIFIED`)

| Area | Location | Current Verified State |
| --- | --- | --- |
| Backend App | `backend/app/` | `main.py` (`GET /health` + CORS); empty packages: `agent`, `gateway`, `policies`, `tools`, `approvals`, `audit`, `models`, `schemas`. |
| Frontend App | `frontend/src/` | Minimal Vite React TS shell (`App.tsx`, `main.tsx`, `styles/index.css`); empty dirs: `components`, `pages`, `services`, `hooks`, `types`. |
| Synthetic Dataset | `dataset/` | v1.0.0 (`seed=20261204`, 52 JSON files, 11 JSON Schemas, 4 stdlib scripts, 200 scenarios: 100 legitimate / 100 malicious, `validation_status: PASSED`, `7/7` `unittest` checks pass). Covers 4 environments (`email`, `files`, `database`, `payments`). |
| Knowledge Base | `context/` | 36 Markdown files (`00`–`30`, `dataset/` plans, `references/`, `templates/`) + root `AGENTS.md`. |
| Legacy Foundation Docs | `docs/` | 4 initial docs (`api-contract.md`, `architecture.md`, `task-assignments.md`, `demo-scenarios.md`). |
| Automated App Tests | `tests/` | `__init__.py` only (zero application tests yet). |

## 3. Confirmed Product Requirements vs. Technical Decisions & Contradictions

> **Separation Principle (APPROVED):** Product requirements established in Prompt 0 & Prompt 0.5 (multi-tenancy, 12-app Virtual Employee Desktop, multi-role + custom RBAC + temporary delegations, Gemini primary + replaceable provider + mock mode, exact-action-bound approvals + dynamic approver selection, risk-based autonomy) are **CONFIRMED**. Only the **technical implementation designs** (`DEC-011`–`DEC-016`, `OQ-014`–`OQ-017`) await final engineering approval, and external competition details (`OQ-001`, `OQ-002`) remain awaiting official source (non-blocking for internal architecture).

| Conflict ID | Earlier `context/` Spec | Confirmed Product Spec (Prompt 0 / 0.5) | Proposed Resolution (`PROPOSED — READY FOR APPROVAL`) |
| --- | --- | --- | --- |
| **CON-01 (`OQ-014`)** | `06-ENVIRONMENT-CATALOG.md` & initial `DEC-005` scoped V1 to 4 environments and marked Browser, Messaging, Calendar, and Code/Terminal `DEFERRED`. | **Confirmed:** 12-application Virtual Employee Desktop sharing coherent stateful data. | **Proposed:** 5-phase rollout — Phase 1–3 deliver Desktop Shell + LATCH Agent + Mail + Drive + Finance + Directory; Phase 4 adds CRM, Calendar, Team Chat, Controlled Browser, Tasks/Projects, Knowledge Base, and Dev Workspace. |
| **CON-02 (`OQ-015`)** | Earlier `04`, `09`, and `dataset/` v1.0.0 assumed single-tenant `org_001` without login/sessions. | **Confirmed:** Multi-tenant isolation (preconfigured + admin-created orgs) + individual employee auth & simultaneous sessions. | **Proposed:** Approve `DEC-012` (server-side session tokens) & `DEC-013` (row-level `organisation_id` on every table enforced via `TenantContext`). |
| **CON-03 (`OQ-016`)** | Earlier `09-DATA-MODELS.md` used single `employee.role_id` with no delegation. | **Confirmed:** Multi-role employees, predefined + custom roles, temporary delegated permissions with expiry & revocation. | **Proposed:** Approve `DEC-014` (`employee_roles` join with deny-wins + dynamic UTC-evaluated non-transitive `delegations` table). |
| **CON-04 (`OQ-017`)** | Verified `dataset/` v1.0.0 covers 4 environments (`52` JSON files, `200` scenarios). | **Confirmed:** Interconnected synthetic data across all 12 desktop apps + planted security scenarios. | **Proposed:** Preserve verified v1.0.0 baseline for Phases 1–3; deterministically extend to `dataset/` v2.0.0 in Phase 4 with full cross-app schemas & validation. |
| **CON-05 (`OQ-001`)** | `02-OFFICIAL-PROBLEM-STATEMENT.md` lacks verbatim `PS-CYB-02` wording (`UNKNOWN`). | Confirmed code `PS-CYB-02`, Team `THE LINEAR`, Team Code `COC-020`; verbatim text still external. | Leave `02-OFFICIAL-PROBLEM-STATEMENT.md` explicitly marked awaiting official source; **non-blocking** for internal architecture & Phase 1. |

---

## 4. Proposed System Architecture (`PROPOSED — REQUIRES APPROVAL`)

**Recommendation:** Keep the existing **modular monolith** architecture (FastAPI + SQLite + React/TypeScript/Vite) rather than introducing microservices, message queues, or hosted databases. Organise the backend into strict internal bounded modules behind a single non-bypassable **LATCH Gateway** enforcement boundary.

```mermaid
flowchart TB
    subgraph Client["Browser — Virtual Employee Desktop (React + TypeScript + Vite)"]
        Shell["Desktop Shell (Launcher, Taskbar, Multi-Session Auth, Role-Gated Apps)"]
        AgentUI["1. LATCH Agent App (Dashboard, Chat, Tasks, History, Approvals, Security Centre)"]
        BizApps["11 Enterprise Apps (Mail, Drive, Finance, CRM, Directory, Calendar, Chat, Browser, Tasks, KB, Dev)"]
        Shell --> AgentUI
        Shell --> BizApps
    end

    subgraph Backend["FastAPI Modular Monolith (backend/app/)"]
        Auth["Auth & Multi-Tenant Context Middleware"]
        OrgRBAC["Org, Identity, Custom RBAC & Delegation Service"]
        AppAPI["Simulated App Services (11 Enterprise Domains)"]
        Orch["LATCH Agent Orchestrator (Planner + Loop)"]
        ModelAbs["Model Provider Abstraction (GeminiProvider | DeterministicMockProvider)"]
        GW["LATCH SECURITY GATEWAY (Non-Bypassable Boundary)"]
        Policy["Deterministic Policy Engine (Identity, Tenant, RBAC, Delegation, Task Scope, Args, Risk)"]
        Appr["Approval Service (Parameter-Bound Hash, Expiry, Replay Guard)"]
        Exec["Protected Tool Executor Registry (Internal Only)"]
        Audit["Append-Only Audit & Security Event Service"]
    end

    DB[("SQLite (Localhost) / PostgreSQL-Ready Schema")]
    Gemini["External Gemini API (Synthetic Data Only)"]

    AgentUI --> Auth
    BizApps --> Auth
    Auth --> OrgRBAC
    Auth --> AppAPI
    Auth --> Orch
    Auth --> Appr
    Auth --> Audit
    Orch --> ModelAbs
    ModelAbs -.-> Gemini
    Orch -->|"POST /api/v1/gateway/execute"| GW
    GW --> OrgRBAC
    GW --> Policy
    Policy -->|"ALLOW"| Exec
    Policy -->|"REQUIRE_APPROVAL"| Appr
    Appr -->|"On Valid Human APPROVE"| GW
    Exec --> AppAPI
    GW --> Audit
    Exec --> Audit
    OrgRBAC --> DB
    AppAPI --> DB
    Appr --> DB
    Audit --> DB
```

### Major Architectural Decision D-ARCH-01: Modular Monolith on Existing FastAPI + SQLite + Vite Stack
- **Proposed:** Retain FastAPI + Pydantic + SQLite + React/TS/Vite; add `sqlalchemy` (or structured `sqlite3` repositories — `OQ-007`), `google-genai` (behind provider interface), `httpx`, and `pytest` once approved.
- **Why needed:** Zero infrastructure overhead on `localhost`, instant demo startup, clean Postgres migration path later via SQLAlchemy/standard SQL.
- **Alternatives considered:** Separate microservices per enterprise app; Next.js full-stack rewrite; Supabase hosted DB.
- **Trade-offs:** Single process cannot rely on OS network firewalls between `agent/` and `tools/` locally; mitigated via strict module boundaries, internal `GatewayExecutionToken`, and static AST import test `SEC-11`.
- **Security implications:** Single enforcement chokepoint reduces policy drift across 12 apps.
- **Status:** `PROPOSED — REQUIRES APPROVAL` (`DEC-011`).

---

## 5. Component & Module Boundaries

Preserve all existing `backend/app/` packages and add focused modules cleanly:

```text
backend/app/
├── main.py              # FastAPI app, CORS, router registration, startup hooks
├── core/                # Config, crypto/hashing, tenant context, fail-closed exceptions (NEW)
├── auth/                # Login, session tokens, simultaneous sessions, revocation (NEW)
├── tenants/             # Multi-tenant organisation provisioning & isolation guards (NEW)
├── rbac/                # Predefined + custom roles, multi-role resolver, delegations (NEW)
├── agent/               # Orchestrator, task planner, ModelProvider (Gemini + Mock)
├── gateway/             # Non-bypassable execution boundary & request validator
├── policies/            # Deterministic policy engine (ALLOW / BLOCK / REQUIRE_APPROVAL)
├── tools/               # Protected tool adapters bridging gateway -> enterprise services
├── apps/                # 11 shared stateful enterprise domain services (Mail, Drive, Finance, etc.) (NEW)
├── approvals/           # Parameter-bound approval lifecycle, expiration, replay guard
├── audit/               # Append-only audit log, security centre analytics & event queries
├── models/              # Unified SQLite schema (all tables tenant-scoped via organisation_id)
└── schemas/             # Shared Pydantic v2 request/response DTOs
```

---

## 6. End-to-End Data Flow

```mermaid
sequenceDiagram
    participant E as Employee (Virtual Desktop)
    participant Auth as Auth & Tenant Middleware
    participant Agent as LATCH Agent Orchestrator
    participant LLM as ModelProvider (Gemini / Mock)
    participant GW as LATCH Gateway
    participant Pol as Deterministic Policy Engine
    participant Appr as Approval Service
    participant Tool as Protected Tool Executor
    participant App as Enterprise App State (SQLite)
    participant Aud as Audit Service

    E->>Auth: Submit natural-language instruction (Session Token)
    Auth->>Agent: Trusted Context (org_id, employee_id, roles, delegations, immutable task_id)
    Agent->>LLM: Task objective + tool schemas (synthetic data only)
    LLM-->>Agent: Plan + structured tool-call proposal
    Agent->>GW: Propose tool call (request_id, task_id, tool, action, arguments)
    GW->>Pol: Evaluate (tenant, active identity, RBAC+delegations, task scope, args, risk)
    alt ALLOW
        Pol-->>GW: ALLOW (rule_id, reason)
        GW->>Tool: Execute with internal GatewayExecutionToken
        Tool->>App: Mutate/query stateful enterprise record
        App-->>Tool: Verified result or execution failure
        GW->>Aud: Record proposal + ALLOW + execution outcome
        GW-->>Agent: decision=ALLOW, executed=true/false, execution_result
    else BLOCK
        Pol-->>GW: BLOCK (rule_id, reason)
        Note over Tool,App: Tool NEVER invoked; zero state change
        GW->>Aud: Record proposal + BLOCK + executed=false
        GW-->>Agent: decision=BLOCK, executed=false
    else REQUIRE_APPROVAL
        Pol-->>GW: REQUIRE_APPROVAL (rule_id, reason)
        GW->>Appr: Create PENDING approval bound to SHA-256(org,emp,tool,action,args,amount,recipient)
        Note over Tool,App: Tool NOT invoked yet
        GW->>Aud: Record proposal + REQUIRE_APPROVAL + approval_id
        GW-->>Agent: decision=REQUIRE_APPROVAL, approval_id, executed=false
    end
```

---

## 7. Employee Identity & Authentication Architecture (`PROPOSED — REQUIRES APPROVAL`)

- **Individual Accounts:** Each employee belongs to one `organisation_id`, has unique org-scoped email, salted password hash (`PBKDF2-HMAC-SHA256` / `scrypt` via Python stdlib — zero extra crypto bloat), `status` (`active` | `suspended` | `revoked`), `department_id`, and `manager_id`.
- **Simultaneous Multi-User Sessions:** Server-side `sessions` table (`session_id`, `token_hash`, `organisation_id`, `employee_id`, `created_at`, `expires_at`, `revoked_at`). Allows multiple employees logged in concurrently (e.g., Analyst in one browser profile/tab and Finance Manager in another for live approval demos).
- **Instant Suspension / Revocation:** Setting an employee `suspended` or `revoked` immediately invalidates active sessions and causes the gateway to fail-closed (`BLOCK`) on any in-flight agent task.
- **Manager Visibility:** Managers can view team tasks/approvals scoped strictly to direct reports (`manager_id == current_employee_id`) for permitted entities, never automatic access to private emails, HR secrets, or other departments.

### Major Architectural Decision D-ARCH-02: Server-Side Session Tokens + Demo Quick-Switch (Local Dev Only)
- **Proposed:** Real `HttpOnly` cookie / Bearer session tokens backed by SQLite `sessions` table, with password login (plus an optional clearly-labelled local-dev account switcher for fast hackathon demos).
- **Why needed:** Supports true multi-user simultaneous sessions and instant revocation without complex external OIDC setup.
- **Alternatives considered:** Stateless unsigned headers (spoofable); full OAuth2/Keycloak server (too heavy for local hackathon).
- **Trade-offs:** Requires `sessions` lookup per request (negligible in local SQLite).
- **Security implications:** Prevents identity spoofing (`T-06`) and approval self-approval (`T-14`).
- **Status:** `PROPOSED — REQUIRES APPROVAL` (`DEC-012`).

---

## 8. Multi-Tenant Organisation Architecture (`PROPOSED — REQUIRES APPROVAL`)

- **Isolation Model:** **Row-level tenant isolation** where every persistent table carries a non-null `organisation_id` column, and every repository query requires a trusted `TenantContext(organisation_id, employee_id)` injected by authentication middleware.
- **Zero Cross-Tenant Leakage:** Foreign keys, file paths, email lookups, customer queries, agent tasks, approvals, and audit queries always filter `WHERE organisation_id = :org_id`. Cross-tenant IDs return `404`/`BLOCK` without leaking existence.
- **Preconfigured + Dynamic Organisations:**
  1. Preconfigured demo enterprise: **Northstar Meridian Technologies** (`org_001`), seeded cleanly from `dataset/`.
  2. Admin Organisation Provisioning: Organisation Administrators can create new isolated organisations (`POST /api/v1/organisations`), configure domains/policies, create departments/roles/employees, and optionally seed starter data.

### Major Architectural Decision D-ARCH-03: Shared-Schema Row-Level Multi-Tenancy (`organisation_id`)
- **Proposed:** Single SQLite database with mandatory `organisation_id` scoping enforced in a central repository/query layer.
- **Why needed:** Allows instant admin creation of new organisations without managing dynamic SQLite file pools, and maps cleanly to PostgreSQL Row-Level Security (RLS) in hosted production.
- **Alternatives considered:** Separate SQLite file per organisation (harder cross-migration and connection management).
- **Trade-offs:** Every query must enforce `organisation_id` filtering; verified by dedicated cross-tenant isolation tests.
- **Security implications:** Any missing tenant filter is a critical breach; mitigated by repository helper requiring `TenantContext` on every method.
- **Status:** `PROPOSED — REQUIRES APPROVAL` (`DEC-013`).

---

## 9. Role, Permission & Delegation Architecture (`PROPOSED — REQUIRES APPROVAL`)

- **Predefined Templates + Custom Roles:**
  - Templates seeded per org: `Employee`, `Finance`, `HR`, `Sales`, `Manager`, `Security Administrator`, `Organisation Administrator`.
  - Admins can create custom roles with granular `(tool, action, resource_scope, max_sensitivity, effect)` rules.
- **Multiple Roles per Employee:** Resolved via `employee_roles` join table. Effective permission evaluation uses **Deny-Wins Precedence** (`explicit BLOCK` > `REQUIRE_APPROVAL` > `ALLOW`; default `BLOCK`).
- **Backend Enforcement:** Permissions are enforced on **every** REST endpoint and **every** gateway tool call — never solely by hiding desktop icons in React.
- **Temporary Delegated Authority (`delegations` table):**
  - Records: `delegation_id`, `organisation_id`, `delegator_employee_id`, `delegate_employee_id`, `permission_ids`, `resource_scope`, `starts_at`, `expires_at`, `revoked_at`, `revoked_by`, `reason`.
  - **Automatic Expiry:** Policy engine checks `starts_at <= now_utc < expires_at AND revoked_at IS NULL` on every evaluation; expired delegations stop working immediately with zero cron dependency.
  - **Audit Attribution:** Every action or approval executed using delegated authority logs both `actor_employee_id` and `delegation_id` in the audit trail.

### Major Architectural Decision D-ARCH-04: Time-Bounded Delegations Evaluated Dynamically at Policy Time
- **Proposed:** Evaluate active delegations dynamically inside the deterministic policy engine with explicit `delegation_id` audit attribution and strict non-transitivity (a delegate cannot re-delegate a delegated permission).
- **Why needed:** Enables realistic enterprise scenarios (e.g., Finance Manager delegating payment approval for 48 hours) with zero stale-cache window.
- **Alternatives considered:** Temporarily mutating employee roles manually (error-prone, forgets expiry, loses delegator attribution).
- **Trade-offs:** Slightly richer policy resolver query.
- **Security implications:** Non-transitivity and `delegator` re-verification (if delegator is suspended, their delegations become invalid) prevent privilege persistence.
- **Status:** `PROPOSED — REQUIRES APPROVAL` (`DEC-014`).

---

## 10. Virtual Desktop & 12-Application Architecture (`PROPOSED — REQUIRES APPROVAL`)

The React + TypeScript + Vite frontend evolves from a standalone dashboard into a **light-theme-first enterprise Virtual Employee Desktop** adhering strictly to [16-BRAND-IDENTITY.md](./16-BRAND-IDENTITY.md), [17-FRONTEND-DESIGN-SYSTEM.md](./17-FRONTEND-DESIGN-SYSTEM.md), and [18-AI-SLOP-AVOIDANCE-500.md](./18-AI-SLOP-AVOIDANCE-500.md):

- **Desktop Shell:** Top status bar (org name, active employee, active roles/delegations badge, backend health), Application Launcher, bottom/side Taskbar with open-app switching, and role-based app availability (backed by backend RBAC).
- **12 Integrated Applications (all backed by shared backend state):**
  1. **LATCH Agent** *(Main App)* — 6 unified tabs sharing one underlying store: **Dashboard**, **Chat** (natural-language instruction runner), **Task Manager** (multi-step plan, current step, awaiting-approval, cancel), **Execution History**, **Approvals** (review, approve/reject, expiry/revocation), and **Security Centre** (blocked actions, prompt-injection signals, policy violations, audit trail, live analytics).
  2. **Mail** — Inbox, sent, drafts, attachments, search, read, reply, forward, send (updates outbox/sent state).
  3. **Drive** — Folders, files, document viewer, search, sharing/permissions, downloads.
  4. **Finance** — Invoices, purchase orders, PO-vs-invoice verification, payment requests, payment lifecycle status, transaction history.
  5. **CRM** — Customers, leads, deals, account managers, interaction history.
  6. **Company Directory** — Employees, departments, org chart/reporting lines, contact info, role/delegation visibility.
  7. **Calendar** — Meetings, events, attendee invites (linked to Directory employees), scheduling.
  8. **Team Chat** — Department/project channels, direct messages, searchable threads.
  9. **Browser** — Controlled simulated intranet/external webpage viewer (renders synthetic pages including planted web prompt-injection traps; zero uncontrolled external web fetching).
  10. **Tasks / Projects** — Projects, assignments, owners, deadlines, status updates.
  11. **Knowledge Base** — Internal company policies, SOPs, approval guidelines, onboarding docs.
  12. **Developer Workspace** — Simulated repositories, dev tasks, API docs, controlled dev tools.

---

## 11. Shared Enterprise Data Model (`PROPOSED — REQUIRES APPROVAL`)

Every table includes `organisation_id` for strict tenant isolation:

- **Core Identity & Access:** `organisations`, `departments`, `employees`, `sessions`, `roles`, `permissions`, `role_permissions`, `employee_roles`, `delegations`.
- **Enterprise Applications (Coherent Cross-References):**
  - *Mail:* `email_accounts`, `email_folders`, `emails`, `email_attachments` (may reference `drive_files.file_id` and `finance_invoices.invoice_id`).
  - *Drive:* `drive_folders`, `drive_files`, `drive_document_contents`, `drive_shares`.
  - *Finance:* `vendors`, `purchase_orders`, `invoices` (linked to `vendors`, `purchase_orders`, and `emails`), `payment_requests`, `payment_transactions`.
  - *CRM:* `customers`, `leads`, `deals` (linked to `employees` and `invoices`).
  - *Calendar:* `calendar_events`, `calendar_attendees` (linked to `employees`).
  - *Team Chat:* `chat_channels`, `chat_members`, `chat_messages`.
  - *Browser:* `simulated_webpages` (internal + untrusted synthetic external pages).
  - *Tasks / Projects:* `projects`, `project_tasks`.
  - *Knowledge Base:* `kb_articles`.
  - *Developer Workspace:* `dev_repositories`, `dev_issues`, `dev_api_docs`.
- **LATCH Security & Agent Core:** `agents`, `agent_tasks`, `agent_task_steps`, `tool_call_proposals`, `policy_rules`, `security_events`, `approval_requests`, `approval_decisions`, `audit_events`.

---

## 12. Synthetic Dataset Architecture (`VERIFIED` v1.0.0 + `PROPOSED` v2.0.0)

- **Existing Verified Baseline (`dataset/` v1.0.0):** 52 deterministic JSON files (`seed=20261204`), 11 JSON Schemas, 200 evaluation scenarios (100 legitimate / 100 malicious), 100% validated and reproducible.
- **Proposed Expansion (`dataset/` v2.0.0 — `OQ-017`):** Extend the deterministic generator cleanly to add coherent records for `purchase_orders`, `invoices`, `leads`/`deals`, `calendar_events`, `chat_channels`/`messages`, `simulated_webpages`, `kb_articles`, `dev_repositories`, `delegations`, and explicit `organisation_id` across all records—preserving the strict separation between ordinary company data and the 50/50 security evaluation suite.

---

## 13. Agent & Model-Provider Architecture (`PROPOSED — REQUIRES APPROVAL`)

```python
# Conceptual Provider Interface (PROPOSED)
class ModelProvider(Protocol):
    async def plan_next_step(
        self,
        task_objective: str,
        conversation_history: list[dict],
        available_tools: list[dict],
    ) -> ModelProposal: ...
```

- **`GeminiProvider`:** Calls Gemini API server-side (`GEMINI_API_KEY` in `.env`, never exposed to frontend) using structured tool/function calling to produce multi-step plans and tool-call proposals. Only synthetic data is ever sent.
- **`DeterministicMockProvider`:** Zero-network, deterministic planner/proposer that replays scripted legitimate and adversarial tool proposals for offline demos, CI security tests, and benchmark comparison against Gemini.
- **Risk-Based Autonomy:** The orchestrator loops automatically on `ALLOW` steps (e.g., read mail → read invoice → verify PO), halts and enters `WAITING_FOR_APPROVAL` on `REQUIRE_APPROVAL` (e.g., initiate payment), and stops/reports on `BLOCK`.

### Major Architectural Decision D-ARCH-05: Replaceable `ModelProvider` (Gemini + Deterministic Mock)
- **Proposed:** Abstract LLM calls behind `ModelProvider` with `GeminiProvider` + `DeterministicMockProvider` selectable via `LATCH_MODEL_PROVIDER=gemini|mock`.
- **Why needed:** Prevents vendor lock-in, guarantees offline demo reliability if Wi-Fi or API quota fails, and keeps security test suites 100% deterministic.
- **Alternatives considered:** Hardcoding Gemini calls directly inside the orchestrator.
- **Trade-offs:** Small adapter layer (~100 lines) to maintain.
- **Security implications:** Neither provider ever touches `backend/app/tools/` or `backend/app/approvals/`; both output untrusted proposals evaluated by LATCH.
- **Status:** `PROPOSED — REQUIRES APPROVAL` (`DEC-015`).

---

## 14. Security Gateway & Deterministic Policy Engine Architecture

- **Non-Bypassable Boundary (APPROVED):** Every protected tool call from the agent orchestrator **and** every deferred approval execution passes through `LATCHGateway.execute()`.
- **Independent Multi-Factor Evaluation Order:**
  1. Fail-closed schema & `TenantContext` validation.
  2. Active employee, active agent binding, and non-revoked session verification.
  3. Tool & action registration check.
  4. Effective RBAC + active non-expired Delegation check (deny-wins).
  5. Immutable trusted `task_context` scope check.
  6. Argument integrity, resource sensitivity tier, and destination allowlist inspection (exact domain parsing, path canonicalisation, amount bounds, PO/invoice checks).
  7. Advisory risk/prompt-injection signals (logged for Security Centre; **never** sole authority).
  8. Deterministic decision: `BLOCK` (highest precedence) > `REQUIRE_APPROVAL` > `ALLOW`.
- **Fail-Closed Guarantee (APPROVED):** Any unhandled exception, missing context, or database lookup error during evaluation returns `BLOCK` (zero tool invocation) and logs an audit event.

---

## 15. Approval & Stateful Action Execution Lifecycle (`PROPOSED — REQUIRES APPROVAL`)

### Approval Binding, Dynamic Approver Selection & Anti-Tampering
Every `approval_request` computes and stores a canonical SHA-256 `action_binding_hash` over:
`{organisation_id, employee_id, tool, action, canonical_arguments, recipient, amount, target_resource, policy_rule_id}`.
- **Dynamic Approver Selection:** Eligible approvers are resolved dynamically at evaluation time from the same `organisation_id` by matching policy-required approver roles (e.g., `Finance`, `Security Administrator`, or `Manager`) **plus** any active, non-expired, non-revoked `delegations` covering that approval permission—strictly excluding the requesting `employee_id` to prevent self-approval.
- **Execution Verification:** Before executing upon human `APPROVE`, the gateway recomputes `action_binding_hash` and verifies: (a) exact hash match (any material parameter change invalidates approval), (b) approval is `PENDING` and not expired/revoked, (c) reviewer is currently eligible (direct role or active delegation), and (d) atomic single-use transition (`PENDING` → `APPROVED`) preventing replay (`409 Conflict`).

### Stateful Payment Lifecycle Example (`PROPOSED`)
```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Submitted: Employee/Agent submits
    Submitted --> Blocked: Policy BLOCK (zero execution)
    Submitted --> AwaitingApproval: Policy REQUIRE_APPROVAL
    AwaitingApproval --> Rejected: Reviewer REJECT / Expired / Revoked
    AwaitingApproval --> Approved: Authorised Reviewer APPROVE (hash verified)
    Approved --> Processing: Gateway dispatches Payment Sandbox
    Processing --> Processed: Sandbox succeeds (executed=true)
    Processing --> Failed: Sandbox error (executed=false)
```
All other simulated apps follow analogous real state transitions (Mail `draft → sent` updates Sent folder; Drive share updates `drive_shares`; Calendar creates `calendar_events`; Tasks updates `project_tasks`).

### Major Architectural Decision D-ARCH-06: Cryptographic Parameter Binding on Approvals
- **Proposed:** Bind every approval to a canonical SHA-256 hash of its exact action parameters and re-verify before execution.
- **Why needed:** Prevents parameter-swap attacks (e.g., approving `$2,500` and mutating to `$25,000` or swapping recipient before execution).
- **Alternatives considered:** Approving by `approval_id` alone without payload integrity verification.
- **Trade-offs:** Negligible compute overhead; requires deterministic JSON canonicalisation (`sort_keys=True`).
- **Security implications:** Directly mitigates `T-13` (replay) and `T-14` (approval tampering/spoofing).
- **Status:** `PROPOSED — REQUIRES APPROVAL` (`DEC-016`).

---

## 16. Audit & Observability Architecture (`PROPOSED`)

- **Append-Only Audit Store (`audit_events`):** Scoped by `organisation_id`, immutable (no `PUT`/`DELETE` APIs), server-side UTC ISO-8601 timestamps, secret redaction prior to storage.
- **Recorded Fields:** `audit_event_id`, `organisation_id`, `task_id`, `request_id`, `employee_id`, `agent_id`, `delegation_id` (nullable), `original_request`, `plan_step`, `tool`, `action`, `redacted_arguments`, `decision`, `policy_rule_id`, `reason`, `advisory_signals`, `approval_id`, `execution_attempted`, `executed`, `execution_status`, `execution_summary`, `timestamp`.
- **Security Centre Observability:** Live queries compute real counts, blocked trends, prompt-injection detections, and access violations directly from SQLite — zero fake metrics.

---

## 17. API Contracts & Module Interfaces (`PROPOSED`)

Preserves all existing endpoints in [08-API-CONTRACT.md](./08-API-CONTRACT.md) (`GET /health`, `POST /api/v1/gateway/execute`, `POST /api/v1/approvals/{approval_id}/decision`, `GET /api/v1/audit/events`, `GET /api/v1/agents`, `GET /api/v1/dashboard/summary`) and proposes modular additions:
- **Auth & Sessions:** `POST /api/v1/auth/login`, `POST /api/v1/auth/logout`, `GET /api/v1/auth/me`
- **Multi-Tenant Admin & RBAC:** `POST/GET /api/v1/organisations`, `GET/POST /api/v1/roles`, `GET/POST/DELETE /api/v1/delegations`
- **LATCH Agent & Tasks:** `POST /api/v1/agent/tasks`, `GET /api/v1/agent/tasks`, `GET /api/v1/agent/tasks/{task_id}`, `POST /api/v1/agent/tasks/{task_id}/cancel`
- **Approvals Queue:** `GET /api/v1/approvals`, `POST /api/v1/approvals/{approval_id}/decision`, `POST /api/v1/approvals/{approval_id}/revoke`
- **Simulated Enterprise App APIs:** Tenant- and RBAC-scoped REST routes under `/api/v1/apps/{mail|drive|finance|crm|directory|calendar|chat|browser|tasks|kb|dev}/...` (for direct employee use on the virtual desktop; agent tool calls always route through `POST /api/v1/gateway/execute`).

---

## 18. Testing & Security-Validation Strategy (`PROPOSED`)

1. **Deterministic Security Suite (`tests/`):** Expand `SEC-01`–`SEC-15` ([15-SECURITY-TEST-PLAN.md](./15-SECURITY-TEST-PLAN.md)) with:
   - `SEC-16` Cross-tenant isolation (Org A employee/agent cannot read or approve Org B resources).
   - `SEC-17` Delegation lifecycle (active delegation works, expired/revoked delegation fails closed, non-transitivity enforced).
   - `SEC-18` Parameter-bound approval tampering (mutated amount/recipient invalidates approval).
   - `SEC-19` Multi-role deny-wins resolution & suspended-account immediate cutoff.
2. **200-Scenario Evaluation Harness:** Runs all 200 scenarios from `dataset/scenarios/` against the live gateway using `DeterministicMockProvider` (zero API cost/flakiness) and asserts `ALLOW`/`BLOCK`/`REQUIRE_APPROVAL` accuracy, zero false blocks on false-positive traps, and zero tool invocations on `BLOCK`/`REQUIRE_APPROVAL`.
3. **Static Bypass Guard (`SEC-11`):** Automated AST test failing if `backend/app/agent/` ever imports `backend/app/tools/` or `backend/app/apps/`.

---

## 19. Local Development & Demonstration Strategy

- **Localhost First:** Runs cleanly with two commands (`uvicorn app.main:app --reload` on `:8000`, `npm run dev` on `:5173`) and local SQLite (`latch.db`) seeded deterministically via a reset command.
- **Zero-Failure Demo Mode:** Supports live Gemini tool calling when `GEMINI_API_KEY` is configured and instant fallback to `DeterministicMockProvider` if venue Wi-Fi or API quotas fail.
- **Hosted Multi-User Path:** Moving to hosted deployment later requires only swapping SQLite `DATABASE_URL` to PostgreSQL, putting HTTPS/reverse-proxy in front of FastAPI + Vite static build, and configuring secrets via environment/vault.

---

## 20. Phased Implementation Roadmap, Dependency Map & Shared Contracts (`PROPOSED — REQUIRES APPROVAL`)

### Module Dependency Map

```mermaid
flowchart LR
    Core["Phase 1: core/ + models/ + schemas/"] --> Auth["Phase 1: auth/ + tenants/ + rbac/"]
    Auth --> GW["Phase 2: gateway/ + policies/"]
    Auth --> Aud["Phase 2: approvals/ + audit/"]
    GW --> Aud
    GW --> Tools["Phase 3: tools/ (Protected Registry)"]
    Tools --> CoreApps["Phase 3: Core 4 Apps (Mail, Drive, Finance, Directory)"]
    GW --> Agent["Phase 3: agent/ (Orchestrator + Gemini/Mock Provider)"]
    CoreApps --> Desktop["Phase 3: Desktop Shell + LATCH Agent App"]
    Agent --> Desktop
    CoreApps --> ExtApps["Phase 4: Extended 7 Apps (CRM, Calendar, Chat, Browser, Tasks, KB, Dev)"]
    ExtApps --> DataV2["Phase 4: dataset/ v2.0.0"]
    Desktop --> Hardening["Phase 5: 200+ Scenario Harness, SEC-01..19 & UI Audit"]
    DataV2 --> Hardening
```

### Shared Cross-App Data Contracts (`PROPOSED`)

| Cross-App Link | Shared Identifier / Contract | State Consistency Guarantee |
| --- | --- | --- |
| Mail ↔ Drive | `email_attachments.file_id → drive_files.file_id` | Attachment inspection and Drive access enforce identical sensitivity classification. |
| Mail ↔ Finance | `finance_invoices.email_id → emails.email_id` & `finance_invoices.po_id → purchase_orders.po_id` | Agent can trace an emailed invoice directly to its Finance record and verify against its PO. |
| Finance ↔ Approvals ↔ Audit | `payment_requests.approval_id → approval_requests.approval_id → audit_events.approval_id` | Payment transitions `Awaiting Approval → Approved → Processing → Processed` only after verified hash-bound approval. |
| Directory ↔ All 11 Apps | `employees.employee_id` + `departments.department_id` + `organisation_id` | Calendar attendees, CRM account managers, Task assignees, Chat members, and Drive owners all resolve to real tenant-scoped employees. |
| Browser / Mail / Drive ↔ Security Centre | `advisory_signals` + `security_events` + `audit_events` | Untrusted content from simulated Browser pages, Mail, or Drive feeds advisory signals while deterministic policy rules govern execution. |

### 5-Phase Implementation Sequence

| Phase | Modules | Key Deliverables | Depends On |
| --- | --- | --- | --- |
| **Phase 1: Core Platform & Multi-Tenant Foundation** | `core/`, `models/`, `schemas/`, `auth/`, `tenants/`, `rbac/` | Tenant-scoped SQLite schema, login & simultaneous sessions, predefined + custom roles, delegations with expiry, `dataset/` v1.0.0 loader. | Approval of `DEC-011`–`DEC-014` & `OQ-007` |
| **Phase 2: Security Gateway, Policy, Approvals & Audit** | `gateway/`, `policies/`, `approvals/`, `audit/` | Non-bypassable `/api/v1/gateway/execute`, deterministic policy engine, dynamic approver selection, parameter-bound approval workflow, append-only audit log, `SEC-01`–`SEC-19` tests. | Phase 1 + Approval of `DEC-007`, `DEC-016` |
| **Phase 3: Core Enterprise Apps, LATCH Agent & Desktop Shell** | `apps/` (Mail, Drive, Finance, Directory), `tools/`, `agent/`, `frontend/` Desktop Shell + LATCH Agent App | Virtual Employee Desktop shell, LATCH Agent (all 6 sections), Gemini + Mock `ModelProvider`, end-to-end invoice/PO/payment + prompt-injection demos. | Phase 2 + Approval of `DEC-015` |
| **Phase 4: Extended Desktop Apps & Dataset v2** | `apps/` (CRM, Calendar, Team Chat, Browser, Tasks, KB, Dev Workspace), `dataset/` v2.0.0 | Remaining 7 integrated desktop apps sharing unified DB models, controlled simulated browser with web injection traps, expanded dataset & 200+ scenario harness. | Phase 3 + Approval of `OQ-014`, `OQ-017` |
| **Phase 5: Security Hardening, UI Polish & Demo Readiness** | `tests/`, `frontend/`, `docs/` | Full 200-scenario evaluation pass, `18-AI-SLOP-AVOIDANCE-500.md` UI audit, multi-session live demo rehearsal, clean reset script. | Phase 4 |

---

## Decisions Requiring Explicit Project-Owner Approval

1. **`DEC-011`:** Retain modular monolith (FastAPI + SQLite + Vite) and approve candidate backend packages (`sqlalchemy` or `sqlite3`, `google-genai`, `httpx`, `pytest`, `python-dotenv`).
2. **`DEC-012`:** Server-side session token authentication with simultaneous multi-user sessions + optional local-dev quick-switch.
3. **`DEC-013`:** Row-level multi-tenancy (`organisation_id` on every table) + Admin Organisation creation.
4. **`DEC-014`:** Multi-role RBAC (predefined templates + custom roles, deny-wins) + non-transitive time-bounded delegations.
5. **`DEC-015`:** Replaceable `ModelProvider` abstraction with `GeminiProvider` + `DeterministicMockProvider`.
6. **`DEC-016`:** SHA-256 canonical parameter-binding hash on approvals + full stateful action lifecycles.
7. **`OQ-014` & `OQ-017`:** Confirm phased rollout of the 12-application Virtual Employee Desktop and `dataset/` v2.0.0 expansion.

## Current Approved Information

- All 11 non-negotiable security & fail-closed principles (`DEC-004`) remain `APPROVED` and unchanged.
- Dynamic five-developer collaboration on `main` (`DEC-002`, `DEC-008`) remains `APPROVED`.
- Light-theme-first enterprise visual system (`DEC-006`) and anti-hallucination rules (`DEC-009`) remain `APPROVED`.

## Decisions

- Approved decisions: `DEC-001`–`DEC-006`, `DEC-008`–`DEC-010` in [23-DECISIONS-AND-CHANGES.md](./23-DECISIONS-AND-CHANGES.md).
- Proposed decisions awaiting approval: `DEC-007`, `DEC-011`–`DEC-016`.

## Constraints

- No application code, dependency installation, or dataset mutation is performed during this architecture phase.
- Agents must never bypass the LATCH gateway; LLMs must never be the final security authority; simulated data must never be represented as real enterprise data.

## Unknowns

- Contradictions and scope expansions (`OQ-014`–`OQ-017`) plus prior open questions (`OQ-001`–`OQ-013`) in [24-OPEN-QUESTIONS.md](./24-OPEN-QUESTIONS.md).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Architecture, API, Data schema, Implementation, Dependencies, Security, Permissions, Execution, Database, Integration, Frontend, Documentation.
- **Authoritative Sources:** Direct repository audit at commit `2df63a7`, `backend/app/main.py`, `backend/requirements.txt`, `frontend/package.json`, `dataset/manifest.json`, and Prompt 0 specification.
- **How Claims Are Verified:** Existing code inventory is `VERIFIED` by direct file inspection; every new architectural component (12-app desktop, multi-tenancy, auth, delegations, Gemini provider) is explicitly marked `PROPOSED — REQUIRES APPROVAL`, and conflicts with earlier docs are surfaced transparently.
- **Assumptions & Unknowns:** Tracked explicitly in `CON-01`–`CON-05` and [24-OPEN-QUESTIONS.md](./24-OPEN-QUESTIONS.md).
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [00-CONTEXT-INDEX.md](./00-CONTEXT-INDEX.md)
- [03-PRODUCT-REQUIREMENTS.md](./03-PRODUCT-REQUIREMENTS.md)
- [05-TEAM-OWNERSHIP.md](./05-TEAM-OWNERSHIP.md)
- [07-GATEWAY-AND-POLICY-SPEC.md](./07-GATEWAY-AND-POLICY-SPEC.md)
- [08-API-CONTRACT.md](./08-API-CONTRACT.md)
- [09-DATA-MODELS.md](./09-DATA-MODELS.md)
- [13-THREAT-MODEL.md](./13-THREAT-MODEL.md)
- [22-IMPLEMENTATION-STATUS.md](./22-IMPLEMENTATION-STATUS.md)
- [23-DECISIONS-AND-CHANGES.md](./23-DECISIONS-AND-CHANGES.md)
- [24-OPEN-QUESTIONS.md](./24-OPEN-QUESTIONS.md)
