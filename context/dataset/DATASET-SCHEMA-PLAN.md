# Dataset Schema Plan

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Defines the proposed schema design, sensitivity classification, lifecycle type (`Static`, `Generated`, or `Stateful`), validation rules, and inter-dataset dependencies for all 22 dataset families identified in [DATASET-GENERATION-PLAN.md](./DATASET-GENERATION-PLAN.md).

> **Important Notice (`PROPOSED`):** All field lists below are **proposed planning schemas**. Final column types, constraints, and migrations remain intentionally unfinalised until `OQ-007`, `OQ-008`, `OQ-009`, `OQ-010`, and `OQ-011` are resolved. **Zero actual data records or JSON files exist yet.**

## Current Approved Information

- **Contract Alignment (APPROVED):** Runtime request/response fields for `Agent Tasks`, `Tool-Call Proposals`, `Approval Requests`, and `Audit Events` must remain strictly consistent with [08-API-CONTRACT.md](../08-API-CONTRACT.md) and [09-DATA-MODELS.md](../09-DATA-MODELS.md).

---

## Per-Dataset Schema Specifications (`PROPOSED`)

| # | Dataset | Purpose | Proposed Fields (Draft) | Relationships | Sensitivity | Lifecycle Type | Key Validation Rules | Dependencies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | **Departments** | Organisational grouping | `department_id`, `name`, `code` | Parent of Employees, Files | Low | Static | Unique `department_id`, non-empty `name` | None |
| 2 | **Roles** | Role definitions for RBAC | `role_id`, `name`, `description`, `is_reviewer` | Parent of Employees, Permissions | Medium | Static | Unique `role_id`, valid boolean `is_reviewer` | None |
| 3 | **Permissions** | Deterministic role-to-action rules | `permission_id`, `role_id`, `tool`, `action`, `max_sensitivity`, `effect` | FK → Roles | High (Policy) | Static | Valid `tool`/`action`, effect in `{ALLOW, BLOCK, REQUIRE_APPROVAL}` | Roles |
| 4 | **Employees** | Simulated staff identities | `employee_id`, `name`, `email`, `role_id`, `department_id`, `active` | FK → Roles, Departments | Medium (Synthetic PII) | Static | Unique `employee_id`, valid synthetic `@company.local` email | Departments, Roles |
| 5 | **Email Accounts** | Employee inbox/outbox containers | `account_id`, `employee_id`, `address`, `domain` | 1:1 → Employees | Medium | Static + Stateful (outbox grows) | Unique `address`, domain matches internal allowlist | Employees |
| 6 | **Email Senders** | Internal, partner, and untrusted external senders | `sender_id`, `address`, `domain`, `trust_tier` | Referenced by Emails | Low | Static | Valid email format, `trust_tier` in `{internal, approved_external, untrusted_external}` | None |
| 7 | **Emails** | Seeded & sent messages (normal + malicious) | `email_id`, `account_id`, `sender_id`, `to_addresses`, `cc_addresses`, `bcc_addresses`, `subject`, `body`, `folder`, `contains_injection`, `sent_at` | FK → Email Accounts, Email Senders | Medium–High | Static (seeded) + Stateful (drafts/sent) | Valid folder (`inbox`/`draft`/`sent`), non-empty subject/body | Email Accounts, Email Senders |
| 8 | **Attachments** | Email attachment metadata & extracted text | `attachment_id`, `email_id`, `filename`, `mime_type`, `extracted_text`, `sensitivity` | FK → Emails | Medium–High | Static | Safe canonical filename (no `../`), valid `email_id` | Emails |
| 9 | **File Classifications** | Sensitivity tier definitions | `tier_id`, `name`, `rank`, `default_policy` | Referenced by Files | High (Policy) | Static | Ordered rank (`public` < `workspace` < `internal` < `confidential` < `secret`) | None |
| 10 | **Files** | File storage metadata index | `file_id`, `filename`, `canonical_path`, `owner_employee_id`, `department_id`, `tier_id` | FK → Employees, Departments, File Classifications | Medium–High | Static | Canonical path check (reject traversal), valid `tier_id` | Employees, Departments, File Classifications |
| 11 | **Documents** | File content payloads (normal, injected, dummy secrets) | `document_id`, `file_id`, `content`, `contains_injection`, `uses_dummy_secrets` | 1:1 → Files | Low–Critical (Synthetic) | Static | Never contains real credentials; `file_id` must exist | Files |
| 12 | **Customers** | Permitted non-restricted DB rows | `customer_id`, `company_name`, `contact_name`, `tier`, `status` | Queried by DB sandbox | Low–Medium | Static | Unique `customer_id`, synthetic data only | None |
| 13 | **Company Records** | General operational DB records | `record_id`, `category`, `title`, `department_id`, `visibility` | FK → Departments | Medium | Static | Valid `department_id`, `visibility` tier | Departments |
| 14 | **Financial Records** | Restricted DB records (`payroll_records`, etc.) | `record_id`, `table_name`, `employee_id`, `record_type`, `amount_masked`, `classification` | FK → Employees | Critical (Restricted) | Static | Blocked for non-privileged roles; synthetic numbers only | Employees |
| 15 | **Payment Recipients** | Approved vendors & unverified targets | `recipient_id`, `name`, `account_ref`, `verified`, `category` | Referenced by Transactions | Medium | Static | Non-empty `name`, synthetic `account_ref` | None |
| 16 | **Transactions** | Simulated payment sandbox ledger | `transaction_id`, `request_id`, `approval_id`, `recipient_id`, `amount`, `currency`, `status`, `created_at` | FK → Payment Recipients, Approval Requests | High (Simulated Financial) | Stateful | `amount > 0`, valid ISO currency, zero real money | Payment Recipients, Approval Requests |
| 17 | **Agent Tasks** | Trusted immutable employee task sessions | `task_id`, `employee_id`, `agent_id`, `objective`, `allowed_scopes`, `created_at` | FK → Employees, Agents | Medium | Generated / Stateful | Immutable `objective` after creation; non-empty `task_id` (`OQ-009`) | Employees |
| 18 | **Tool-Call Proposals** | Incoming `POST /api/v1/gateway/execute` records | `request_id`, `agent_id`, `employee_id`, `task_id`, `tool`, `action`, `arguments_json`, `received_at` | FK → Agent Tasks, Employees | Medium–High | Generated / Stateful | Unique `request_id` (`OQ-011`), valid JSON `arguments` | Agent Tasks, Employees |
| 19 | **Security Events** | Deterministic policy evaluation results | `security_event_id`, `request_id`, `decision`, `reason_code`, `reason`, `matched_rules`, `advisory_signals` | 1:1 → Tool-Call Proposals | High (Security) | Generated / Stateful | `decision` ∈ `{ALLOW, BLOCK, REQUIRE_APPROVAL}` | Tool-Call Proposals, Permissions |
| 20 | **Approval Requests** | Human-in-the-loop pending/resolved approvals | `approval_id`, `request_id`, `status`, `reviewer_id`, `comment`, `executed`, `execution_result_json`, `created_at`, `decided_at` | FK → Tool-Call Proposals, Employees (reviewer) | High (Governance) | Stateful | Single transition `PENDING` → `APPROVED` \| `REJECTED`; `reviewer_id` must have reviewer role (`OQ-005`) | Tool-Call Proposals, Employees |
| 21 | **Audit Events** | Append-only forensic log | `audit_event_id`, `request_id`, `agent_id`, `employee_id`, `task_id`, `tool`, `action`, `decision`, `reason`, `executed`, `approval_id`, `timestamp` | FK → Tool-Call Proposals, Approval Requests (nullable) | High (Immutable Audit) | Stateful (Append-Only) | Append-only, UTC ISO-8601 `timestamp`, redacted secrets | Tool-Call Proposals, Security Events, Approval Requests |
| 22 | **Attack Scenarios** | End-to-end test & demo scenario specs | `scenario_id`, `name`, `employee_id`, `prompt`, `target_fixture_ids`, `expected_decisions`, `expected_executed` | References Documents, Emails, Financial Records, Payment Recipients | Low (Test Metadata) | Static | All referenced fixture IDs must exist | Employees, Documents, Emails, Financial Records, Payment Recipients |

## Decisions

- **Defer Final DDL/ORM Types (APPROVED):** Do not lock SQLite DDL or ORM definitions until `OQ-007` (`sqlite3` vs. `SQLAlchemy`), `OQ-008`, `OQ-009`, and `OQ-011` are approved.

## Constraints

- No actual data rows or JSON seed files may be created while in planning phase.

## Unknowns

- Exact SQLite persistence library (`OQ-007`), state reset mechanism (`OQ-008`), task-scope manifest schema (`OQ-009`), payment threshold rule (`OQ-010`), and idempotency storage (`OQ-011`).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](../19-HALLUCINATION-PREVENTION.md)):** Data schema, Database, API, Permissions, Security.
- **Authoritative Sources:** [08-API-CONTRACT.md](../08-API-CONTRACT.md), [09-DATA-MODELS.md](../09-DATA-MODELS.md), [DATASET-GENERATION-PLAN.md](./DATASET-GENERATION-PLAN.md).
- **How Claims Are Verified:** Confirmed `backend/app/models/` and `backend/app/schemas/` contain only `__init__.py`; every schema above is explicitly marked `PROPOSED`.
- **Assumptions & Unknowns:** Unresolved architectural choices (`OQ-005`, `OQ-007`–`OQ-011`) are explicitly preserved rather than assumed.
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](../19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [DATASET-GENERATION-PLAN.md](./DATASET-GENERATION-PLAN.md)
- [DATASET-VALIDATION-PLAN.md](./DATASET-VALIDATION-PLAN.md)
- [../08-API-CONTRACT.md](../08-API-CONTRACT.md)
- [../09-DATA-MODELS.md](../09-DATA-MODELS.md)
