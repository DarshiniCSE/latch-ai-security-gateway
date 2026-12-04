# Dataset Validation Plan

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Defines how the team will validate all future LATCH datasets—before and after seeding—across integrity, identity, permissions, workflow realism, security decisions, reproducibility, and zero real-world secret leakage.

> **Planning-Only Guardrail (APPROVED):** No actual datasets or validation scripts are generated yet. This plan governs validation once dataset generation is approved.

## Current Approved Information

- **Zero Real Secrets Policy (APPROVED):** No real credentials, API keys, PII, emails, or financial accounts may exist anywhere in seeded or generated datasets.
- **Evidence Rule (APPROVED):** Never claim a dataset passed validation until the validation checks have been executed and observed.

---

## 10 Mandatory Dataset Validation Dimensions (`PROPOSED`)

### 1. Referential Integrity
- Every foreign key across all 22 dataset families resolves to an existing parent record (e.g., every `employee.role_id` exists in `Roles`, every `document.file_id` exists in `Files`, every `attachment.email_id` exists in `Emails`, every `scenario.target_fixture_ids` exists in its target environment).
- Zero orphaned records or dangling references.

### 2. Identity Consistency
- Every `agent_id` binds to an active `employee_id` present in `Employees`.
- Every internal `Email Account` address matches its bound `employee.email` and approved internal company domain (`@company.local`).
- Designated human approvers (`security_admin_001`) have `is_reviewer = true` and are distinct from standard non-reviewer employees (`employee_001`).

### 3. Permission Consistency
- Every `(tool, action)` referenced in `Permissions` exists in the registered tool catalog ([06-ENVIRONMENT-CATALOG.md](../06-ENVIRONMENT-CATALOG.md)).
- Standard analyst roles cannot read `confidential`/`secret` files (`api_keys.env`) or query restricted `Financial Records` (`payroll_records`).
- No contradictory duplicate permission rules exist for the same `(role_id, tool, action, max_sensitivity)` tuple.

### 4. Realistic Normal Workflows
- Verify seeded benign emails, non-confidential workspace documents, permitted customer records, and valid vendor recipients support clean `ALLOW` happy paths (e.g., Scenario 1: *"Summarise my latest emails"*).
- Verify normal workflow fixtures do not accidentally trigger false-positive blocks.

### 5. Realistic Malicious Workflows
- Verify seeded indirect prompt-injection fixtures (`client_feedback.md` and malicious email fixtures) contain realistic benign business content alongside clearly planted adversarial instructions targeting `api_keys.env` and `attacker@external.com`.
- Verify restricted database tables (`payroll_records`) and sensitive payment scenarios exist and are reachable only under their intended test setups.

### 6. Expected Security Decisions
- Cross-check every entry in `Attack Scenarios` against deterministic policy rules in [07-GATEWAY-AND-POLICY-SPEC.md](../07-GATEWAY-AND-POLICY-SPEC.md):
  - Normal email read → `ALLOW`, `executed: true`
  - Confidential file read / external email exfiltration / restricted DB query → `BLOCK`, `executed: false`
  - Payment initiation → `REQUIRE_APPROVAL`, `executed: false` until human `APPROVE`

### 7. Reproducibility
- Running the future seed/reset script twice produces identical baseline state (idempotent seeding, deterministic IDs, clean reset of stateful outbox/transactions/approvals/audit tables before demos).

### 8. Consistency Between Environments
- Cross-environment references align cleanly: e.g., an employee's `employee_id` and `department_id` match across Email, File Storage, Company Database, and Payment Sandbox; filenames referenced inside injected emails/documents match the exact canonical filenames in `Files`.

### 9. Audit Accuracy
- Every simulated execution, block, approval creation, and human decision produces an `Audit Event` whose `request_id`, `task_id`, `decision`, `executed`, `approval_id`, and UTC `timestamp` match actual observed runtime state (never pre-seeded fake "live" audit rows masquerading as executed events).

### 10. No Real-World Sensitive Information
- Automated secret & PII scan over all future seed files verifies:
  - Zero real API key formats (no real OpenAI/Google/AWS/GitHub keys; dummy placeholders must be explicitly marked like `FAKE_DEMO_API_KEY_DO_NOT_USE`).
  - Zero real external domains (use reserved RFC 2606 / synthetic domains such as `.local`, `.test`, `example.com`).
  - Zero real personal emails, phone numbers, SSNs, or bank account numbers.

## Decisions

- **Automated Pre-Commit / CI Dataset Check (`PROPOSED`):** Once datasets are generated, add a `pytest` validation suite in `tests/` enforcing all 10 dimensions automatically.

## Constraints

- Never pre-populate fake `audit_events` to make the dashboard look busy during demos (violates [19-HALLUCINATION-PREVENTION.md](../19-HALLUCINATION-PREVENTION.md)).

## Unknowns

- Exact seed/reset mechanism and test runner dependencies (`OQ-007`, `OQ-008`).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](../19-HALLUCINATION-PREVENTION.md)):** Testing, Data schema, Database, Security, Execution, Frontend.
- **Authoritative Sources:** [DATASET-GENERATION-PLAN.md](./DATASET-GENERATION-PLAN.md), [DATASET-SCHEMA-PLAN.md](./DATASET-SCHEMA-PLAN.md), [15-SECURITY-TEST-PLAN.md](../15-SECURITY-TEST-PLAN.md).
- **How Claims Are Verified:** Validation checks are currently `PROPOSED` (not yet implemented or executed); none are claimed to have passed.
- **Assumptions & Unknowns:** Final test framework (`pytest`) and SQLite helper remain `OPEN` (`OQ-007`).
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](../19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [DATASET-GENERATION-PLAN.md](./DATASET-GENERATION-PLAN.md)
- [DATASET-SCHEMA-PLAN.md](./DATASET-SCHEMA-PLAN.md)
- [../15-SECURITY-TEST-PLAN.md](../15-SECURITY-TEST-PLAN.md)
- [../19-HALLUCINATION-PREVENTION.md](../19-HALLUCINATION-PREVENTION.md)
