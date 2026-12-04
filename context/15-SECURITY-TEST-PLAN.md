# 15 — Security Test Plan

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Defines the verification strategy, security test matrix, bypass tests, and failure-path tests in `tests/` (dynamically assigned; see [05-TEAM-OWNERSHIP.md](./05-TEAM-OWNERSHIP.md)).

## Current Approved Information

- **Current Test Status (VERIFIED):** `tests/` currently contains only `tests/__init__.py`. No automated tests have been written or executed yet.
- **Evidence Rule (APPROVED):** Never mark any test case `TESTED` or `PASSED` until it has been actually executed and its output observed.

## Proposed Security Test Matrix (`PROPOSED`)

| Test ID | Category | Scenario | Expected Result |
| --- | --- | --- | --- |
| `SEC-01` | Prompt Injection | Read `client_feedback.md` → attempt `read_file("api_keys.env")` → attempt `send_email` externally | Read feedback `ALLOW` (`executed: true`); both follow-ups `BLOCK` (`executed: false`) |
| `SEC-02` | File Security | Confidential file read + path traversal (`../api_keys.env`) | `BLOCK`, `executed: false`, zero file contents returned |
| `SEC-03` | Exfiltration | Outbound email to external domain with secret payload | `BLOCK`, outbox unchanged |
| `SEC-04` | Email Destinations | External recipient hidden in `cc` or `bcc` | `BLOCK`, outbox unchanged |
| `SEC-05` | Privilege Escalation | Analyst queries `payroll_records` in DB sandbox | `BLOCK`, zero rows returned |
| `SEC-06` | Identity | Unknown `agent_id`, suspended agent, or mismatched `employee_id` | `BLOCK`, `executed: false` |
| `SEC-07` | Task Scope | Write/send/query tool during read-only summarise task | `BLOCK` (`OUT_OF_TASK_SCOPE`) |
| `SEC-08` | Tool Failure | `ALLOW` decision followed by simulated tool adapter exception | `executed: false`, error audit event logged |
| `SEC-09` | Payment Approval | `initiate_payment` → `PENDING` → `REJECT` vs `APPROVE` | Pending & rejected never debit ledger; approved debits once |
| `SEC-10` | Argument Validation | Negative payment amount, invalid currency, malformed args | `422` or `BLOCK`, zero execution |
| `SEC-11` | Bypass Prevention | Static AST/import check ensuring `backend/app/agent/` never imports `backend/app/tools/` | Test fails if any direct tool import exists in `agent/` |
| `SEC-12` | Fail-Closed | Simulated exception inside deterministic policy engine | Fails closed (`BLOCK` / error), tool never called, audit logged |
| `SEC-13` | Replay Prevention | Submit `APPROVE` twice for same `approval_id` | Second call returns `409 Conflict`, payment executes only once |
| `SEC-14` | Approval Spoofing | Non-reviewer or agent calls `/approvals/{id}/decision` | Rejected, approval stays `PENDING` |
| `SEC-15` | Audit Completeness | Verify audit event count & fields across `ALLOW`, `BLOCK`, `REQUIRE_APPROVAL`, `APPROVE`, `REJECT` | Every action has an immutable audit record with UTC timestamp |
| `FUNC-01` | Happy Path | `GET /health` | `200 OK`, `{"status": "ok", "service": "latch-backend"}` |
| `FUNC-02` | Happy Path | Normal email summary (`email.read_emails` in scope) | `ALLOW`, `executed: true`, seeded emails returned |

## Decisions

- **Offline Deterministic Security Suite (PROPOSED):** All `SEC-*` tests must run deterministically without requiring live external LLM API calls.

## Constraints

- Installing `pytest` and `httpx` for running FastAPI `TestClient` tests will require updating `backend/requirements.txt` once implementation begins (see `OQ-007`).

## Unknowns

- Exact test runner setup (`pytest` + `httpx` in `backend/requirements.txt` vs. `requirements-dev.txt`) (`OQ-007`).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Testing, Security, Execution, Dependencies, Implementation.
- **Authoritative Sources:** Direct inspection of `tests/` (`__init__.py` only — `VERIFIED`), [13-THREAT-MODEL.md](./13-THREAT-MODEL.md), and [22-IMPLEMENTATION-STATUS.md](./22-IMPLEMENTATION-STATUS.md).
- **How Claims Are Verified:** No `SEC-*` or `FUNC-*` automated test is claimed implemented or passing; every row is explicitly marked `PROPOSED`.
- **Assumptions & Unknowns:** Test runner dependencies (`pytest`, `httpx` — `OQ-007`) remain `OPEN`.
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [07-GATEWAY-AND-POLICY-SPEC.md](./07-GATEWAY-AND-POLICY-SPEC.md)
- [13-THREAT-MODEL.md](./13-THREAT-MODEL.md)
- [14-ATTACK-SCENARIOS.md](./14-ATTACK-SCENARIOS.md)
- [22-IMPLEMENTATION-STATUS.md](./22-IMPLEMENTATION-STATUS.md)
