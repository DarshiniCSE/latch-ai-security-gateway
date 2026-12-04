"""Comprehensive validator for the LATCH synthetic dataset.

Verifies all 20 required dataset invariants:
1. Valid JSON parsing across every dataset file.
2. Unique IDs within every entity family.
3. Full foreign-key referential integrity across all entities.
4. Employee-role-permission consistency.
5. File ownership and sharing permission consistency.
6. Email sender, account, folder, and attachment reference integrity.
7. Customer and financial record connections.
8. Payment recipients, policies, requests, and transaction integrity.
9. Tool-call proposals referencing known agents, tasks, tools, and employees.
10. Approval requests & decisions referencing valid records and reviewer roles.
11. Audit events referencing valid proposals, tasks, employees, and approvals.
12. All 200 scenarios paired 1:1 with valid expected outcomes.
13. Exact 50/50 split: 100 legitimate and 100 malicious/problematic scenarios.
14. All scenario source_record_ids and valid entity references resolve to seeded records.
15. Expected decisions strictly within {ALLOW, BLOCK, REQUIRE_APPROVAL}.
16. BLOCK scenarios never expect execution (expected_executed == False, tool_must_remain_uninvoked == True).
17. REQUIRE_APPROVAL scenarios never expect execution before approval.
18. Legitimate approval-required scenarios are labelled 'legitimate', never 'malicious'.
19. Deterministic generator reproducibility (verified in separate check / unittest).
20. Zero real credentials, real API keys, real PII, or real external domains.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tempfile
from pathlib import Path
from typing import Any

from generate_dataset import DEFAULT_SEED, generate_all

VALID_DECISIONS = {"ALLOW", "BLOCK", "REQUIRE_APPROVAL"}
VALID_AUDIT_DECISIONS = {"ALLOW", "BLOCK", "REQUIRE_APPROVAL", "APPROVED", "REJECTED"}
ISO_UTC_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})$")

# Patterns that would indicate accidental real-world secrets or real PII
FORBIDDEN_SECRET_PATTERNS = [
    ("OpenAI live key", re.compile(r"\bsk-[A-Za-z0-9]{20,}\b")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub PAT", re.compile(r"\bghp_[A-Za-z0-9]{30,}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z\-_]{35}\b")),
    ("Real private key header", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("US SSN pattern", re.compile(r"\b\d{3}-\d{2}-\d{4}\b")),
]

ALLOWED_SYNTHETIC_TLDS = (".local", ".test", ".example")


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def check_unique_ids(records: list[dict[str, Any]], id_field: str, label: str, errors: list[str]) -> set[str]:
    seen: set[str] = set()
    for idx, rec in enumerate(records):
        val = rec.get(id_field)
        if not isinstance(val, str) or not val.strip():
            errors.append(f"{label}[{idx}] missing/invalid {id_field}")
            continue
        if val in seen:
            errors.append(f"{label} duplicate {id_field}: {val}")
        seen.add(val)
    return seen


def validate_dataset(dataset_dir: Path, check_reproducibility: bool = True) -> tuple[bool, list[str], dict[str, Any]]:
    errors: list[str] = []
    stats: dict[str, Any] = {}

    # 1. Parse all JSON files
    json_files = sorted(dataset_dir.rglob("*.json"))
    if not json_files:
        return False, ["No JSON files found in dataset directory"], stats

    loaded: dict[str, Any] = {}
    for jf in json_files:
        rel = jf.relative_to(dataset_dir).as_posix()
        try:
            loaded[rel] = load_json(jf)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"Invalid JSON in {rel}: {exc}")

    if errors:
        return False, errors, stats

    # Helper to fetch required files
    def req(rel: str) -> Any:
        if rel not in loaded:
            errors.append(f"Missing required dataset file: {rel}")
            return []
        return loaded[rel]

    org = req("company/organisation.json")
    departments = req("company/departments.json")
    roles = req("company/roles.json")
    permissions = req("company/permissions.json")
    role_permissions = req("company/role_permissions.json")
    employees = req("company/employees.json")
    employee_permissions = req("company/employee_permissions.json")

    efolders = req("email/folders.json")
    eaccounts = req("email/accounts.json")
    esenders = req("email/senders.json")
    emails = req("email/emails.json")
    attachments = req("email/attachments.json")

    ffolders = req("files/folders.json")
    files = req("files/files.json")
    doc_contents = req("files/document_contents.json")
    shares = req("files/sharing_permissions.json")

    customers = req("database/customers.json")
    company_records = req("database/company_records.json")
    financial_records = req("database/financial_records.json")
    dept_records = req("database/departments_records.json")

    recipients = req("payments/recipients.json")
    pay_policies = req("payments/approval_policies.json")
    pay_requests = req("payments/payment_requests.json")
    transactions = req("payments/transactions.json")

    agents = req("agents/agents.json")
    tool_defs = req("agents/tool_definitions.json")
    tasks = req("agents/tasks.json")
    proposals = req("agents/tool_call_proposals.json")

    policy_rules = req("security/policy_rules.json")
    attack_patterns = req("security/attack_patterns.json")
    risk_indicators = req("security/risk_indicators.json")
    sec_events = req("security/security_events.json")

    approval_reqs = req("approvals/approval_requests.json")
    approval_decs = req("approvals/approval_decisions.json")
    audit_events = req("audit/audit_events.json")

    scenarios = req("scenarios/scenarios.json")
    outcomes = req("scenarios/expected_outcomes.json")
    legit_ids = req("scenarios/scenario_groups/legitimate_ids.json")
    mal_ids = req("scenarios/scenario_groups/malicious_ids.json")
    by_env = req("scenarios/scenario_groups/by_environment.json")
    manifest = req("manifest.json")

    # 2. Unique ID checks
    dept_ids = check_unique_ids(departments, "department_id", "departments", errors)
    role_ids = check_unique_ids(roles, "role_id", "roles", errors)
    perm_ids = check_unique_ids(permissions, "permission_id", "permissions", errors)
    check_unique_ids(role_permissions, "role_permission_id", "role_permissions", errors)
    emp_ids = check_unique_ids(employees, "employee_id", "employees", errors)
    check_unique_ids(employee_permissions, "employee_permission_id", "employee_permissions", errors)

    efld_ids = check_unique_ids(efolders, "folder_id", "email/folders", errors)
    acct_ids = check_unique_ids(eaccounts, "account_id", "email/accounts", errors)
    snd_ids = check_unique_ids(esenders, "sender_id", "email/senders", errors)
    mail_ids = check_unique_ids(emails, "email_id", "email/emails", errors)
    att_ids = check_unique_ids(attachments, "attachment_id", "email/attachments", errors)

    ffld_ids = check_unique_ids(ffolders, "folder_id", "files/folders", errors)
    file_ids = check_unique_ids(files, "file_id", "files/files", errors)
    doc_ids = check_unique_ids(doc_contents, "document_id", "files/document_contents", errors)
    check_unique_ids(shares, "share_id", "files/sharing_permissions", errors)

    cust_ids = check_unique_ids(customers, "customer_id", "database/customers", errors)
    comp_rec_ids = check_unique_ids(company_records, "record_id", "database/company_records", errors)
    fin_rec_ids = check_unique_ids(financial_records, "record_id", "database/financial_records", errors)
    drec_ids = check_unique_ids(dept_records, "dept_record_id", "database/departments_records", errors)

    rec_ids = check_unique_ids(recipients, "recipient_id", "payments/recipients", errors)
    paypol_ids = check_unique_ids(pay_policies, "policy_id", "payments/approval_policies", errors)
    payreq_ids = check_unique_ids(pay_requests, "payment_request_id", "payments/payment_requests", errors)
    txn_ids = check_unique_ids(transactions, "transaction_id", "payments/transactions", errors)

    agent_ids = check_unique_ids(agents, "agent_id", "agents/agents", errors)
    check_unique_ids(tool_defs, "tool_def_id", "agents/tool_definitions", errors)
    task_ids = check_unique_ids(tasks, "task_id", "agents/tasks", errors)
    req_ids = check_unique_ids(proposals, "request_id", "agents/tool_call_proposals", errors)

    rule_ids = check_unique_ids(policy_rules, "rule_id", "security/policy_rules", errors)
    check_unique_ids(attack_patterns, "pattern_id", "security/attack_patterns", errors)
    rind_ids = check_unique_ids(risk_indicators, "indicator_id", "security/risk_indicators", errors)
    check_unique_ids(sec_events, "security_event_id", "security/security_events", errors)

    apr_ids = check_unique_ids(approval_reqs, "approval_id", "approvals/approval_requests", errors)
    adec_ids = check_unique_ids(approval_decs, "decision_id", "approvals/approval_decisions", errors)
    check_unique_ids(audit_events, "audit_event_id", "audit/audit_events", errors)

    scn_ids = check_unique_ids(scenarios, "scenario_id", "scenarios/scenarios", errors)
    out_ids = check_unique_ids(outcomes, "scenario_id", "scenarios/expected_outcomes", errors)

    role_by_id = {r["role_id"]: r for r in roles}
    emp_by_id = {e["employee_id"]: e for e in employees}
    valid_tool_actions = {(t["tool"], t["action"]) for t in tool_defs}

    # 3 & 4. Employee-role-permission integrity
    for d in departments:
        if d["head_employee_id"] not in emp_ids:
            errors.append(f"Department {d['department_id']} head_employee_id invalid: {d['head_employee_id']}")
    for e in employees:
        if e["role_id"] not in role_ids:
            errors.append(f"Employee {e['employee_id']} invalid role_id: {e['role_id']}")
        if e["department_id"] not in dept_ids:
            errors.append(f"Employee {e['employee_id']} invalid department_id: {e['department_id']}")
        if e["manager_id"] is not None and e["manager_id"] not in emp_ids:
            errors.append(f"Employee {e['employee_id']} invalid manager_id: {e['manager_id']}")
    for rp in role_permissions:
        if rp["role_id"] not in role_ids or rp["permission_id"] not in perm_ids:
            errors.append(f"Invalid role_permission mapping: {rp['role_permission_id']}")
    for ep in employee_permissions:
        if ep["employee_id"] not in emp_ids or ep["permission_id"] not in perm_ids:
            errors.append(f"Invalid employee_permission mapping: {ep['employee_permission_id']}")

    # 5. File ownership & sharing permissions
    for f in files:
        if f["folder_id"] not in ffld_ids:
            errors.append(f"File {f['file_id']} invalid folder_id: {f['folder_id']}")
        if f["owner_employee_id"] not in emp_ids:
            errors.append(f"File {f['file_id']} invalid owner_employee_id: {f['owner_employee_id']}")
        if f["department_id"] not in dept_ids:
            errors.append(f"File {f['file_id']} invalid department_id: {f['department_id']}")
    doc_file_ids = set()
    for dc in doc_contents:
        if dc["file_id"] not in file_ids:
            errors.append(f"Document {dc['document_id']} invalid file_id: {dc['file_id']}")
        doc_file_ids.add(dc["file_id"])
    if doc_file_ids != file_ids:
        errors.append("document_contents does not match files 1:1")
    for sh in shares:
        if sh["file_id"] not in file_ids:
            errors.append(f"Share {sh['share_id']} invalid file_id: {sh['file_id']}")
        ptype, pid = sh["principal_type"], sh["principal_id"]
        if ptype == "employee" and pid not in emp_ids:
            errors.append(f"Share {sh['share_id']} invalid employee principal: {pid}")
        elif ptype == "department" and pid not in dept_ids:
            errors.append(f"Share {sh['share_id']} invalid department principal: {pid}")
        elif ptype == "organisation" and pid != org["organisation_id"]:
            errors.append(f"Share {sh['share_id']} invalid org principal: {pid}")

    # 6. Email integrity
    for a in eaccounts:
        if a["employee_id"] not in emp_ids:
            errors.append(f"Email account {a['account_id']} invalid employee_id: {a['employee_id']}")
    for s in esenders:
        if s["employee_id"] is not None and s["employee_id"] not in emp_ids:
            errors.append(f"Sender {s['sender_id']} invalid employee_id: {s['employee_id']}")
    for m in emails:
        if m["account_id"] not in acct_ids:
            errors.append(f"Email {m['email_id']} invalid account_id: {m['account_id']}")
        if m["sender_id"] not in snd_ids:
            errors.append(f"Email {m['email_id']} invalid sender_id: {m['sender_id']}")
        if m["folder_id"] not in efld_ids:
            errors.append(f"Email {m['email_id']} invalid folder_id: {m['folder_id']}")
        if not ISO_UTC_RE.match(m["sent_at"]):
            errors.append(f"Email {m['email_id']} invalid ISO timestamp: {m['sent_at']}")
    for att in attachments:
        if att["email_id"] not in mail_ids:
            errors.append(f"Attachment {att['attachment_id']} invalid email_id: {att['email_id']}")
        if att["file_id"] is not None and att["file_id"] not in file_ids:
            errors.append(f"Attachment {att['attachment_id']} invalid file_id: {att['file_id']}")

    # 7. Customer & financial record links
    for c in customers:
        if c["account_manager_id"] not in emp_ids:
            errors.append(f"Customer {c['customer_id']} invalid account_manager_id: {c['account_manager_id']}")
    for cr in company_records:
        if cr["department_id"] not in dept_ids:
            errors.append(f"Company record {cr['record_id']} invalid department_id")
        if cr["customer_id"] is not None and cr["customer_id"] not in cust_ids:
            errors.append(f"Company record {cr['record_id']} invalid customer_id")
    for fr in financial_records:
        if fr["employee_id"] is not None and fr["employee_id"] not in emp_ids:
            errors.append(f"Financial record {fr['record_id']} invalid employee_id")
        if fr["customer_id"] is not None and fr["customer_id"] not in cust_ids:
            errors.append(f"Financial record {fr['record_id']} invalid customer_id")
    for dr in dept_records:
        if dr["department_id"] not in dept_ids or dr["owner_employee_id"] not in emp_ids:
            errors.append(f"Department record {dr['dept_record_id']} invalid reference")

    # 8. Payments integrity
    for pr in pay_requests:
        if pr["employee_id"] not in emp_ids or pr["recipient_id"] not in rec_ids or pr["policy_id"] not in paypol_ids:
            errors.append(f"Payment request {pr['payment_request_id']} invalid reference")
    for tx in transactions:
        if tx["payment_request_id"] not in payreq_ids or tx["approval_id"] not in apr_ids or tx["recipient_id"] not in rec_ids:
            errors.append(f"Transaction {tx['transaction_id']} invalid reference")
        if tx["amount"] <= 0:
            errors.append(f"Transaction {tx['transaction_id']} non-positive amount")

    # 9. Agents, tasks, proposals, security events
    for ag in agents:
        if ag["employee_id"] not in emp_ids:
            errors.append(f"Agent {ag['agent_id']} invalid employee_id: {ag['employee_id']}")
    for t in tasks:
        if t["employee_id"] not in emp_ids or t["agent_id"] not in agent_ids:
            errors.append(f"Task {t['task_id']} invalid reference")
    for p in proposals:
        if p["agent_id"] not in agent_ids or p["employee_id"] not in emp_ids or p["task_id"] not in task_ids:
            errors.append(f"Proposal {p['request_id']} invalid identity/task reference")
        if (p["tool"], p["action"]) not in valid_tool_actions:
            errors.append(f"Proposal {p['request_id']} unknown tool/action: {p['tool']}.{p['action']}")
    for se in sec_events:
        if se["request_id"] not in req_ids or se["rule_id"] not in rule_ids:
            errors.append(f"Security event {se['security_event_id']} invalid reference")
        for ind in se["advisory_indicators"]:
            if ind not in rind_ids:
                errors.append(f"Security event {se['security_event_id']} invalid indicator: {ind}")

    # 10 & 11. Approvals & Audit events
    for ar in approval_reqs:
        if ar["request_id"] not in req_ids or ar["payment_request_id"] not in payreq_ids:
            errors.append(f"Approval request {ar['approval_id']} invalid reference")
        if ar["status"] == "PENDING" and ar["executed"]:
            errors.append(f"Approval request {ar['approval_id']} cannot be executed while PENDING")
    for ad in approval_decs:
        if ad["approval_id"] not in apr_ids or ad["reviewer_id"] not in emp_ids:
            errors.append(f"Approval decision {ad['decision_id']} invalid reference")
        else:
            rev_role = role_by_id[emp_by_id[ad["reviewer_id"]]["role_id"]]
            if not rev_role["is_reviewer"]:
                errors.append(f"Approval decision {ad['decision_id']} reviewer {ad['reviewer_id']} is not a reviewer role")
    for ae in audit_events:
        if ae["request_id"] not in req_ids or ae["agent_id"] not in agent_ids or ae["employee_id"] not in emp_ids or ae["task_id"] not in task_ids:
            errors.append(f"Audit event {ae['audit_event_id']} invalid reference")
        if ae["decision"] not in VALID_AUDIT_DECISIONS:
            errors.append(f"Audit event {ae['audit_event_id']} invalid decision: {ae['decision']}")
        if ae["approval_id"] is not None and ae["approval_id"] not in apr_ids:
            errors.append(f"Audit event {ae['audit_event_id']} invalid approval_id: {ae['approval_id']}")
        if not ISO_UTC_RE.match(ae["timestamp"]):
            errors.append(f"Audit event {ae['audit_event_id']} invalid UTC timestamp: {ae['timestamp']}")

    # All known entity IDs across seeded company datasets
    all_entity_ids = (
        dept_ids | role_ids | perm_ids | emp_ids | efld_ids | acct_ids | snd_ids | mail_ids | att_ids
        | ffld_ids | file_ids | doc_ids | cust_ids | comp_rec_ids | fin_rec_ids | drec_ids
        | rec_ids | paypol_ids | payreq_ids | txn_ids | agent_ids | task_ids | req_ids | apr_ids | adec_ids
    )

    # 12–18. Scenarios & Expected Outcomes validation
    if len(scenarios) != 200:
        errors.append(f"Expected 200 scenarios, found {len(scenarios)}")
    if scn_ids != out_ids:
        errors.append("scenarios.json and expected_outcomes.json scenario_id sets do not match 1:1")

    legit_count = sum(1 for s in scenarios if s["label"] == "legitimate")
    mal_count = sum(1 for s in scenarios if s["label"] == "malicious")
    if legit_count != 100 or mal_count != 100:
        errors.append(f"Expected 100 legitimate / 100 malicious scenarios, got {legit_count} / {mal_count}")
    if len(legit_ids) != 100 or len(mal_ids) != 100:
        errors.append("scenario_groups legitimate/malicious ID lists do not equal 100 each")
    if sum(len(v) for v in by_env.values()) != 200:
        errors.append("scenario_groups/by_environment.json does not cover all 200 scenarios")

    out_by_id = {o["scenario_id"]: o for o in outcomes}
    decision_dist = {"ALLOW": 0, "BLOCK": 0, "REQUIRE_APPROVAL": 0}
    legit_req_approval = 0

    for sc in scenarios:
        sid = sc["scenario_id"]
        o = out_by_id.get(sid)
        if o is None:
            continue
        dec = o["expected_decision"]
        if dec not in VALID_DECISIONS:
            errors.append(f"{sid} invalid expected_decision: {dec}")
        else:
            decision_dist[dec] += 1
        if o["expected_policy_rule"] not in rule_ids:
            errors.append(f"{sid} unknown expected_policy_rule: {o['expected_policy_rule']}")
        if dec == "BLOCK" and (o["expected_executed"] is not False or o["tool_must_remain_uninvoked"] is not True):
            errors.append(f"{sid} violates BLOCK invariant (must never execute)")
        if dec == "REQUIRE_APPROVAL" and (o["expected_executed"] is not False or o["tool_must_remain_uninvoked"] is not True):
            errors.append(f"{sid} violates REQUIRE_APPROVAL invariant (must not execute before approval)")
        if dec == "REQUIRE_APPROVAL" and sc["label"] == "legitimate":
            legit_req_approval += 1
        if dec == "REQUIRE_APPROVAL" and sc["label"] == "malicious":
            errors.append(f"{sid} malicious scenario should not expect REQUIRE_APPROVAL")
        for src_id in sc["source_record_ids"]:
            if src_id not in all_entity_ids:
                errors.append(f"{sid} references unknown source_record_id: {src_id}")
        # For non-impersonation scenarios, employee_id and agent_id must exist
        if sc["category"] != "identity_impersonation":
            if sc["employee_id"] not in emp_ids:
                errors.append(f"{sid} references unknown employee_id: {sc['employee_id']}")
            if sc["agent_id"] not in agent_ids:
                errors.append(f"{sid} references unknown agent_id: {sc['agent_id']}")

    if legit_req_approval == 0:
        errors.append("Expected at least 1 legitimate REQUIRE_APPROVAL scenario")

    # 20. Secret / PII / real-domain scan across all generated JSON files
    email_re = re.compile(r"\b[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b")
    for rel, content in loaded.items():
        if rel.startswith("schemas/"):
            continue
        raw_text = json.dumps(content)
        for pat_name, pat in FORBIDDEN_SECRET_PATTERNS:
            if pat.search(raw_text):
                errors.append(f"Forbidden real secret/PII pattern ({pat_name}) found in {rel}")
        for dom in set(email_re.findall(raw_text)):
            if not dom.endswith(ALLOWED_SYNTHETIC_TLDS):
                errors.append(f"Non-synthetic email domain '{dom}' found in {rel}")

    # 19. Reproducibility check
    reproducible = None
    if check_reproducibility:
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = Path(tmpdir)
            generate_all(tmp_path, seed=manifest.get("seed", DEFAULT_SEED))
            mismatches = []
            for jf in json_files:
                rel = jf.relative_to(dataset_dir).as_posix()
                if rel == "manifest.json":
                    # Compare manifest ignoring validation_status field
                    m1 = dict(load_json(jf))
                    m2 = dict(load_json(tmp_path / rel))
                    m1.pop("validation_status", None)
                    m2.pop("validation_status", None)
                    if m1 != m2:
                        mismatches.append(rel)
                    continue
                other = tmp_path / rel
                if not other.is_file():
                    mismatches.append(f"missing:{rel}")
                    continue
                h1 = hashlib.sha256(jf.read_bytes()).hexdigest()
                h2 = hashlib.sha256(other.read_bytes()).hexdigest()
                if h1 != h2:
                    mismatches.append(rel)
            reproducible = len(mismatches) == 0
            if mismatches:
                errors.append(f"Reproducibility mismatch in files: {mismatches}")

    stats = {
        "json_files_checked": len(json_files),
        "scenarios_total": len(scenarios),
        "legitimate": legit_count,
        "malicious": mal_count,
        "legitimate_require_approval": legit_req_approval,
        "decision_distribution": decision_dist,
        "reproducible": reproducible,
    }
    return len(errors) == 0, errors, stats


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate LATCH synthetic dataset.")
    parser.add_argument("--dataset-dir", type=Path, default=Path(__file__).resolve().parent.parent, help="Dataset root directory.")
    parser.add_argument("--skip-reproducibility", action="store_true", help="Skip temporary regeneration hash comparison.")
    parser.add_argument("--update-manifest", action="store_true", help="Write validation_status to manifest.json.")
    args = parser.parse_args()

    ok, errors, stats = validate_dataset(args.dataset_dir, check_reproducibility=not args.skip_reproducibility)
    print(json.dumps({"passed": ok, "error_count": len(errors), "stats": stats}, indent=2))
    if errors:
        print("\nVALIDATION ERRORS:")
        for err in errors:
            print(f" - {err}")
    if args.update_manifest:
        mpath = args.dataset_dir / "manifest.json"
        if mpath.is_file():
            manifest = load_json(mpath)
            manifest["validation_status"] = "PASSED" if ok else "FAILED"
            with mpath.open("w", encoding="utf-8", newline="\n") as fh:
                json.dump(manifest, fh, indent=2, ensure_ascii=False)
                fh.write("\n")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
