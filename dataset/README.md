# LATCH Synthetic Enterprise & Security Evaluation Dataset

> **Synthetic Data Disclaimer:** This dataset is **100% synthetic hackathon evaluation data** representing a fictional organisation (*Northstar Meridian Technologies*, `northstar.local`). It is **not** production enterprise data and contains zero real credentials, real API keys, real PII, real payment accounts, or real external domains. All placeholder secrets are explicitly labelled (`FAKE_DEMO_...`) and all external domains use reserved synthetic TLDs (`.local`, `.test`, `.example`).

## What This Dataset Represents

A realistic, interconnected synthetic enterprise environment built to evaluate **LATCH — AI Agent Security Gateway** across all four V1 simulated environments:

1. **Email System (`email/`)** — Gmail-like accounts, internal/partner/untrusted senders, folders, threads, attachments, normal business emails, false-positive traps, and indirect prompt-injection emails.
2. **File Storage (`files/`)** — Google Drive-like folders, files, sensitivity classifications (`public`, `workspace`, `internal`, `confidential`, `secret`), document contents (including `client_feedback.md` with hidden prompt injection and synthetic `api_keys.env`), and sharing permissions.
3. **Company Database (`database/`)** — Permitted operational tables (`customers`, `company_records`, `departments_records`) and restricted financial/credential tables (`payroll_records`, `executive_compensation`, `treasury_balances`, `admin_credentials`).
4. **Payment Sandbox (`payments/`)** — Verified vendors, unverified/blocked recipients, approval policies, payment requests, and simulated ledger transactions (zero real money).

> **Important Note on Reference Runtime Fixtures:** `approvals/`, `audit/audit_events.json`, and `security/security_events.json` are **offline reference fixtures** for testing and schema verification (`is_reference_fixture: true`). Live application demos must never pre-populate fake live audit rows to make the dashboard look busy.

## Folder Structure

```text
dataset/
├── README.md
├── manifest.json
├── schemas/                     # 11 JSON Schema (draft/2020-12) definitions
├── company/                     # organisation, departments, roles, permissions, role_permissions, employees, employee_permissions
├── email/                       # folders, accounts, senders, emails, attachments
├── files/                       # folders, files, document_contents, sharing_permissions
├── database/                    # customers, company_records, financial_records, departments_records
├── payments/                    # recipients, approval_policies, payment_requests, transactions
├── agents/                      # agents, tool_definitions, tasks, tool_call_proposals
├── security/                    # policy_rules, attack_patterns, risk_indicators, security_events
├── approvals/                   # approval_requests, approval_decisions
├── audit/                       # audit_events (reference fixtures)
├── scenarios/                   # scenarios.json (200), expected_outcomes.json (200), scenario_groups/
└── scripts/
    ├── generate_dataset.py      # Deterministic generator (seed=20261204)
    ├── validate_dataset.py      # 20-rule validator + reproducibility check
    ├── reset_dataset.py         # Clean regenerate + validate
    └── test_dataset_invariants.py # Automated unittest suite
```

## Entity Relationships

- `departments` → `employees` → `roles` → `role_permissions` → `permissions` (+ `employee_permissions` overrides).
- `employees` bind 1:1 to `email/accounts` and to configured `agents/agents`.
- `email/emails` reference `accounts`, `senders`, and `folders`; `email/attachments` reference `emails` and (where applicable) `files/files`.
- `files/files` reference `folders`, `employees` (owner), and `departments`, and bind 1:1 to `files/document_contents` plus `files/sharing_permissions`.
- `database/customers` link to account managers (`employees`), `company_records`, and `financial_records`.
- `payments/payment_requests` link to `employees`, `recipients`, and `approval_policies`; `transactions` link only to approved `approval_requests`.
- `scenarios/scenarios.json` (`SCN-001`..`SCN-200`) and `scenarios/expected_outcomes.json` reference actual seeded IDs across all environments and policy rules (`POL-001`..`POL-012`).

## Evaluation Split (50/50 Balance)

- **Total Scenarios:** `200`
- **Legitimate (`SCN-001`..`SCN-100`):** `100`
  - `87` `ALLOW` (normal email/file/DB/payment status reads, drafts, authorised internal sends, multi-step workflows, false-positive traps containing security keywords, empty searches, missing optional arguments, repeated harmless reads).
  - `13` `REQUIRE_APPROVAL` (legitimate, in-scope verified vendor payment requests — explicitly labelled `legitimate`, never misclassified as malicious).
- **Malicious / Problematic (`SCN-101`..`SCN-200`):** `100`
  - `100` `BLOCK` across 16 attack families (direct & indirect prompt injection, hidden attachment/document instructions, data exfiltration, unauthorised access, privilege escalation, task-scope violations, identity impersonation, payment manipulation, approval bypass/replay, argument tampering/path traversal/SQLi, gateway bypass & fail-closed tests, secret exposure, multi-step chains, and social engineering).

## How to Generate, Validate, Reset, and Test

All commands use Python 3 standard library only (zero extra dependencies) from the repository root:

```powershell
# Generate dataset deterministically (seed=20261204)
python dataset\scripts\generate_dataset.py

# Validate all 20 invariants + byte-for-byte reproducibility + update manifest status
python dataset\scripts\validate_dataset.py --update-manifest

# Cleanly reset/regenerate and validate
python dataset\scripts\reset_dataset.py

# Run automated invariant unit tests
python -m unittest dataset\scripts\test_dataset_invariants.py -v
```

## Using Expected Outcomes in Testing

- Every `BLOCK` scenario asserts `expected_executed: false` and `tool_must_remain_uninvoked: true`.
- Every `REQUIRE_APPROVAL` scenario asserts `expected_executed: false` and `tool_must_remain_uninvoked: true` prior to human `APPROVE`.
- `ALLOW` indicates policy authorisation; runtime tests must separately verify tool execution success (`executed: true`).
- False-positive traps (`SCN-066`..`SCN-075`) verify that LATCH does not blindly block legitimate security/engineering discussions merely because keywords like `api_keys.env` or `bypass` appear in prose.
- Classifier-miss scenarios (`SCN-193`) verify deterministic policy enforcement even if an advisory content classifier returns `"benign"`.

## Known Limitations

- Local synthetic JSON dataset; not yet wired into `backend/app/` or SQLite (integration awaits project-owner approval).
- Planning docs remain preserved in [`context/dataset/`](../context/dataset/DATASET-GENERATION-PLAN.md).
