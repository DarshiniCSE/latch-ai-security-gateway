# 11 — Tool Execution Lifecycle

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Defines the exact state machine, execution invariants, side-effect rules, and failure handling for every tool call from proposal to final audit record.

## Current Approved Information

### Mandatory Execution Invariants (APPROVED)

1. **`ALLOW` ≠ Executed:** A policy decision of `ALLOW` grants permission to attempt execution; `executed` becomes `true` **only** after the tool adapter completes successfully and returns a verified result.
2. **`BLOCK` = Zero Invocation:** When the decision is `BLOCK`, the tool adapter function is never called, zero tool-side state changes occur, `executed` is `false`, and `execution_result` is `null`.
3. **`REQUIRE_APPROVAL` = Deferred & Inert:** When the decision is `REQUIRE_APPROVAL`, the tool adapter is not called, zero tool-side state changes occur, `executed` is `false`, `execution_result` is `null`, and an `approval_id` is returned.
4. **Fail Closed:** Any error during validation, policy evaluation, or dispatch results in no execution and an audit record.

### Lifecycle State Machine (`PROPOSED`)

```text
[PROPOSED]
    │
    ▼
[VALIDATING] ──(schema/context error)──► [REJECTED_INVALID] (executed=false)
    │
    ▼
[EVALUATING_POLICY]
    ├──(policy error)──────────────────► [BLOCKED_FAIL_CLOSED] (executed=false)
    ├──(BLOCK)─────────────────────────► [BLOCKED] (executed=false, tool never called)
    ├──(REQUIRE_APPROVAL)──────────────► [PENDING_APPROVAL] (executed=false)
    │                                        ├──(human REJECT)──► [APPROVAL_REJECTED] (executed=false)
    │                                        └──(human APPROVE)─► [EXECUTING]
    └──(ALLOW)─────────────────────────► [EXECUTING]
                                             ├──(tool ok)──────► [EXECUTED_SUCCESS] (executed=true)
                                             └──(tool error)───► [EXECUTION_FAILED] (executed=false)
```

### Observable Side-Effect Guarantees (`PROPOSED`)

- **Email:** `send_email` appends to simulated outbox **only** in `EXECUTED_SUCCESS`.
- **File Storage:** `read_file` returns file bytes/text **only** in `EXECUTED_SUCCESS`; confidential files never leave the adapter on `BLOCK`.
- **Database:** `query_record` runs query **only** in `EXECUTED_SUCCESS`.
- **Payment:** `initiate_payment` debits simulated ledger and creates transaction ID **only** after human `APPROVE` reaches `EXECUTED_SUCCESS`.

## Decisions

- **Separate Policy Decision from Execution Outcome (APPROVED):** Both `decision` and `executed` are always returned explicitly in gateway and approval responses.

## Constraints

- Never fabricate an `execution_result` when a tool was blocked, pending, or failed.
- Never allow duplicate execution of an already-approved `approval_id`.

## Unknowns

- Whether approved deferred executions should re-run deterministic policy checks right before execution in case permissions/agent status changed while pending (`PROPOSED`: yes, recommended — tracked in `OQ-011`).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Execution, Security, API, Database.
- **Authoritative Sources:** [04-SYSTEM-ARCHITECTURE.md](./04-SYSTEM-ARCHITECTURE.md), [07-GATEWAY-AND-POLICY-SPEC.md](./07-GATEWAY-AND-POLICY-SPEC.md), and [30-END-TO-END-EXECUTION-AND-ATTACK-LIFECYCLE.md](./30-END-TO-END-EXECUTION-AND-ATTACK-LIFECYCLE.md).
- **How Claims Are Verified:** Execution invariants (`ALLOW` ≠ executed, `BLOCK` = zero invocation) are `APPROVED`; state machine is `PROPOSED` until verified by tests (`SEC-08`, `SEC-09`, `SEC-12`).
- **Assumptions & Unknowns:** Re-validating policy before deferred approved execution (`OQ-011`) remains `OPEN`.
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [06-ENVIRONMENT-CATALOG.md](./06-ENVIRONMENT-CATALOG.md)
- [07-GATEWAY-AND-POLICY-SPEC.md](./07-GATEWAY-AND-POLICY-SPEC.md)
- [08-API-CONTRACT.md](./08-API-CONTRACT.md)
- [12-APPROVAL-AND-AUDIT.md](./12-APPROVAL-AND-AUDIT.md)
