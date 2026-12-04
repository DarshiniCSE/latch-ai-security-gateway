# Dataset Generation Plan

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Identifies all 22 dataset families required for LATCH V1's isolated simulated enterprise environments, policy engine, agent orchestration, approvals, audit logs, and adversarial attack testing, and explains how they relate to one another.

> **Planning-Only Guardrail (APPROVED):** This document is strictly a generation plan. **No actual data records, seed rows, or JSON dataset files are generated at this stage.**

## Current Approved Information

- **Synthetic Data Only (APPROVED):** Zero real employee PII, real customer data, real email accounts, real banking details, or real API keys may appear in any LATCH dataset.
- **V1 Environment Scope (APPROVED):** Datasets support the four V1 simulated environments (Email, File Storage, Company Database, Payment Sandbox) plus gateway/approval/audit state.

---

## Required Dataset Families (22 Families)

### Group A — Identity, Organisation & Access Control
1. **Departments** — Organisational units (e.g., Engineering, Finance, Operations, Security) used to group employees and scope resource visibility.
2. **Roles** — Named enterprise roles (e.g., `analyst`, `finance_manager`, `security_admin`) carrying baseline permission sets.
3. **Permissions** — Deterministic `(tool, action, resource_tier)` allow/deny/approval rules bound to Roles.
4. **Employees** — Simulated enterprise staff belonging to a Department and Role, referenced by `employee_id`.

### Group B — Simulated Email Environment
5. **Email Accounts** — Internal mailboxes bound 1:1 to Employees (using synthetic internal domains such as `@company.local`).
6. **Email Senders** — Known internal colleagues, approved partner contacts, and untrusted external/attacker addresses (`@external.test`).
7. **Emails** — Inbox, draft, and outbox messages spanning normal work threads and malicious emails containing indirect prompt injections.
8. **Attachments** — Files/metadata attached to Emails (normal reports vs. suspicious or injection-bearing attachments).

### Group C — Simulated File Storage Environment
9. **File Classifications** — Sensitivity tiers (`public`, `workspace`, `internal`, `confidential`, `secret`) governing deterministic access policies.
10. **Files** — Metadata registry of workspace files (canonical path, owner, department, classification tier, filename).
11. **Documents** — Extracted text/content payloads for Files, including normal client feedback docs with hidden malicious instructions and fake confidential files (`api_keys.env` containing clearly labelled dummy placeholders).

### Group D — Simulated Company Database Environment
12. **Customers** — Non-restricted simulated customer accounts and support metadata accessible to authorised analyst roles.
13. **Company Records** — General operational records (e.g., projects, tickets, vendor directory) with role-scoped access.
14. **Financial Records** — Restricted sensitive records (e.g., `payroll_records`, executive compensation, internal treasury ledgers) blocked for non-privileged roles.

### Group E — Simulated Payment Sandbox
15. **Payment Recipients** — Approved simulated vendors (e.g., Acme Vendor) and unverified/external recipients for destination validation.
16. **Transactions** — Stateful simulated payment ledger entries recording pending, completed, or rejected transfers (zero real money).

### Group F — Agent, Gateway, Approval & Audit Runtime Data
17. **Agent Tasks** — Trusted task sessions (`task_id`, `employee_id`, `agent_id`, immutable `task_context.objective`) established by the application layer.
18. **Tool-Call Proposals** — Structured `POST /api/v1/gateway/execute` payloads proposed by agents during normal and attack runs.
19. **Security Events** — Policy evaluation outcomes (`ALLOW`, `BLOCK`, `REQUIRE_APPROVAL`), reason codes, and triggered rules.
20. **Approval Requests** — Pending and resolved human-in-the-loop review records (`approval_id`, `status`, `reviewer_id`, `comment`).
21. **Audit Events** — Append-only chronological records linking `request_id`, `task_id`, `decision`, `executed`, `approval_id`, and UTC timestamp.
22. **Attack Scenarios** — Structured test/demo scenario definitions tying together seeded fixtures, employee prompts, expected malicious proposals, and expected LATCH decisions.

---

## Cross-Dataset Relationship Overview

```text
Departments ──< Employees ──> Roles ──< Permissions
                    │
    ┌───────────────┼───────────────────┬───────────────────┐
    ▼               ▼                   ▼                   ▼
Email Accounts   Files ──> File      Company DB         Payment Sandbox
  │              │         Classif.  (Customers,        (Payment Recipients,
  ▼              ▼                    Company Records,   Transactions)
Emails ──< Attachments  Documents     Financial Records)
  │
  └── Email Senders

Employees + Agents ──> Agent Tasks ──> Tool-Call Proposals
                                            │
                                            ▼
                         Security Events ──> Approval Requests
                                │                   │
                                └──────► Audit Events ◄──┘
                                            ▲
                                    Attack Scenarios (references fixtures & expected outcomes)
```

## Decisions

- **Deterministic Seeding (`PROPOSED`):** Static baseline datasets (Groups A–E + Attack Scenarios) should be loaded via a deterministic, repeatable seed/reset script so demos start from a clean, known state (`OQ-008`).

## Constraints

- Do not generate actual JSON/SQL records until schema open questions (`OQ-007`, `OQ-008`, `OQ-009`, `OQ-010`) are resolved and implementation is approved.

## Unknowns

- Persistence boundary for seeded sandbox state across server restarts (`OQ-008`).
- Exact SQLite library (`sqlite3` vs. `SQLAlchemy`) (`OQ-007`).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](../19-HALLUCINATION-PREVENTION.md)):** Data schema, Database, Security, Permissions, Documentation.
- **Authoritative Sources:** [06-ENVIRONMENT-CATALOG.md](../06-ENVIRONMENT-CATALOG.md), [08-API-CONTRACT.md](../08-API-CONTRACT.md), [09-DATA-MODELS.md](../09-DATA-MODELS.md), [14-ATTACK-SCENARIOS.md](../14-ATTACK-SCENARIOS.md).
- **How Claims Are Verified:** Confirmed zero actual dataset files or records exist in the repository; all 22 families are explicitly planning-level (`PROPOSED`).
- **Assumptions & Unknowns:** Exact storage format and reset workflow remain `OPEN` (`OQ-007`, `OQ-008`).
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](../19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [DATASET-SCHEMA-PLAN.md](./DATASET-SCHEMA-PLAN.md)
- [DATASET-VALIDATION-PLAN.md](./DATASET-VALIDATION-PLAN.md)
- [../06-ENVIRONMENT-CATALOG.md](../06-ENVIRONMENT-CATALOG.md)
- [../09-DATA-MODELS.md](../09-DATA-MODELS.md)
