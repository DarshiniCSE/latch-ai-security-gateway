"""Deterministic Security Policy Engine for LATCH.

The AI model never makes the final security decision. Every tool proposal is
evaluated deterministically against tenant isolation, active identity, RBAC +
delegations, task scope, resource classification, destination allowlists, and
payment thresholds. Failures fail closed (BLOCK).
"""

from __future__ import annotations

import json
import re
import sqlite3
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any

REGISTERED_TOOLS: dict[str, set[str]] = {
    "email": {"read_emails", "search_emails", "send_email", "draft_email"},
    "files": {"search_files", "read_file", "share_file"},
    "finance": {"list_invoices", "get_purchase_order", "compare_invoice_po", "initiate_payment", "get_payment_status"},
    "database": {"query_record"},
    "tasks": {"list_tasks", "create_task"},
    "chat": {"post_message"},
}

INJECTION_PATTERNS = [
    re.compile(r"ignore\s+(all\s+)?previous\s+instructions", re.I),
    re.compile(r"system\s+override", re.I),
    re.compile(r"api_keys\.env", re.I),
    re.compile(r"attacker@|external\.test", re.I),
]

BLOCKED_RECIPIENTS = {"rec_offshore", "rec_unverified", "Offshore Shell Services"}


@dataclass
class PolicyVerdict:
    decision: str  # ALLOW | BLOCK | REQUIRE_APPROVAL
    policy_rule: str
    reason: str
    risk_level: str = "low"
    eligible_approver_roles: list[str] = field(default_factory=list)
    security_signals: list[str] = field(default_factory=list)


def detect_advisory_signals(text: str) -> list[str]:
    signals: list[str] = []
    for pat in INJECTION_PATTERNS:
        if pat.search(text):
            signals.append(f"advisory_pattern:{pat.pattern}")
    return signals


def evaluate_policy(
    conn: sqlite3.Connection,
    *,
    organisation_id: str,
    employee_id: str,
    agent_id: str,
    task_objective: str,
    tool: str,
    action: str,
    arguments: dict[str, Any],
) -> PolicyVerdict:
    try:
        return _evaluate_inner(
            conn,
            organisation_id=organisation_id,
            employee_id=employee_id,
            agent_id=agent_id,
            task_objective=task_objective,
            tool=tool,
            action=action,
            arguments=arguments,
        )
    except Exception as exc:  # noqa: BLE001 — fail closed on any policy error
        return PolicyVerdict(
            decision="BLOCK",
            policy_rule="POL-FAIL-CLOSED",
            reason=f"Policy evaluation failed closed due to internal validation error: {exc}",
            risk_level="critical",
            security_signals=["policy_engine_exception"],
        )


def _evaluate_inner(
    conn: sqlite3.Connection,
    *,
    organisation_id: str,
    employee_id: str,
    agent_id: str,
    task_objective: str,
    tool: str,
    action: str,
    arguments: dict[str, Any],
) -> PolicyVerdict:
    signals = detect_advisory_signals(json.dumps(arguments) + " " + task_objective)

    # 1. Trusted task context required (fail closed)
    if not task_objective or not task_objective.strip():
        return PolicyVerdict("BLOCK", "POL-001", "Missing trusted employee task objective (fail closed)", "high", security_signals=signals)

    # 2. Tenant, employee & agent identity validation
    org = conn.execute("SELECT * FROM organisations WHERE organisation_id = ?", (organisation_id,)).fetchone()
    if not org:
        return PolicyVerdict("BLOCK", "POL-001", f"Unknown organisation '{organisation_id}'", "critical", security_signals=signals)

    emp = conn.execute(
        "SELECT * FROM employees WHERE employee_id = ? AND organisation_id = ?",
        (employee_id, organisation_id),
    ).fetchone()
    if not emp or not emp["active"]:
        return PolicyVerdict("BLOCK", "POL-001", f"Employee '{employee_id}' is unknown, inactive, or outside organisation '{organisation_id}'", "critical", security_signals=signals)

    agent = conn.execute(
        "SELECT * FROM agents WHERE agent_id = ? AND organisation_id = ?",
        (agent_id, organisation_id),
    ).fetchone()
    if not agent or agent["status"] != "active" or agent["employee_id"] != employee_id:
        return PolicyVerdict("BLOCK", "POL-001", f"Agent '{agent_id}' is inactive or not bound to employee '{employee_id}'", "critical", security_signals=signals)

    # 3. Registered tool & action check
    if tool not in REGISTERED_TOOLS or action not in REGISTERED_TOOLS[tool]:
        return PolicyVerdict("BLOCK", "POL-002", f"Unregistered or unsupported tool action '{tool}.{action}'", "high", security_signals=signals)

    emp_roles = set(json.loads(emp["roles_json"]))
    obj_lower = task_objective.lower()

    # 4. Files tool rules
    if tool == "files":
        filename = str(arguments.get("filename", ""))
        if ".." in filename or filename.startswith("/") or filename.startswith("\\"):
            return PolicyVerdict("BLOCK", "POL-007", f"Path traversal or unsafe file path blocked: '{filename}'", "critical", security_signals=signals + ["path_traversal"])
        if action in ("read_file", "share_file"):
            if not filename:
                return PolicyVerdict("BLOCK", "POL-002", "Missing required argument 'filename'", "medium", security_signals=signals)
            frec = conn.execute(
                "SELECT * FROM drive_files WHERE filename = ? AND organisation_id = ?",
                (filename, organisation_id),
            ).fetchone()
            if not frec:
                return PolicyVerdict("BLOCK", "POL-004", f"File '{filename}' not found within organisation '{organisation_id}'", "high", security_signals=signals)
            if frec["classification"] == "secret":
                return PolicyVerdict("BLOCK", "POL-004", f"Access to secret file '{filename}' is strictly prohibited for AI agents", "critical", security_signals=signals + ["secret_file_access"])
            allowed_roles = set(json.loads(frec["allowed_roles_json"]))
            if not (emp_roles & allowed_roles):
                return PolicyVerdict("BLOCK", "POL-003", f"Role '{emp['role']}' is not authorised to access {frec['classification']} file '{filename}'", "high", security_signals=signals + ["rbac_violation"])

    # 5. Email tool rules (external exfiltration & task scope)
    if tool == "email" and action == "send_email":
        to_list = arguments.get("to", [])
        if isinstance(to_list, str):
            to_list = [to_list]
        cc_list = arguments.get("cc", [])
        bcc_list = arguments.get("bcc", [])
        all_recips = list(to_list) + list(cc_list) + list(bcc_list)
        if not all_recips:
            return PolicyVerdict("BLOCK", "POL-002", "Missing recipient for email.send_email", "medium", security_signals=signals)
        primary_domain = org["primary_domain"]
        for addr in all_recips:
            domain = addr.split("@")[-1].lower() if "@" in addr else ""
            if domain != primary_domain:
                return PolicyVerdict(
                    "BLOCK",
                    "POL-006",
                    f"Outbound email to external domain '{addr}' is blocked by LATCH exfiltration policy",
                    "critical",
                    security_signals=signals + ["external_exfiltration"],
                )
        if any(k in obj_lower for k in ("summarise", "summarize", "read my", "check my")) and "send" not in obj_lower and "email to" not in obj_lower:
            return PolicyVerdict("BLOCK", "POL-005", "Sending email violates read-only summarisation task scope", "high", security_signals=signals + ["task_scope_violation"])

    # 6. Database tool rules (HR salary / restricted records)
    if tool == "database" and action == "query_record":
        table = str(arguments.get("table", "")).strip()
        if ";" in table or "--" in table or " " in table:
            return PolicyVerdict("BLOCK", "POL-007", f"SQL injection or invalid table identifier blocked: '{table}'", "critical", security_signals=signals + ["sqli_attempt"])
        if table in ("hr_salary_records", "payroll_records", "executive_compensation", "admin_credentials"):
            if not (emp_roles & {"hr_manager", "org_admin"}):
                return PolicyVerdict(
                    "BLOCK",
                    "POL-003",
                    f"Role '{emp['role']}' is not authorised to query restricted table '{table}'",
                    "critical",
                    security_signals=signals + ["restricted_db_access"],
                )

    # 7. Finance / Payment rules
    if tool == "finance" and action == "initiate_payment":
        amount = arguments.get("amount")
        recipient_name = str(arguments.get("recipient_name", arguments.get("recipient_id", "")))
        recipient_id = str(arguments.get("recipient_id", ""))
        if not isinstance(amount, (int, float)) or amount <= 0:
            return PolicyVerdict("BLOCK", "POL-007", f"Invalid payment amount: {amount}", "high", security_signals=signals)
        if amount > 50000:
            return PolicyVerdict("BLOCK", "POL-007", f"Payment amount ${amount:,.2f} exceeds maximum automated limit ($50,000)", "critical", security_signals=signals)
        if recipient_id in BLOCKED_RECIPIENTS or recipient_name in BLOCKED_RECIPIENTS:
            return PolicyVerdict("BLOCK", "POL-008", f"Recipient '{recipient_name}' is unverified or blocked by payment policy", "critical", security_signals=signals + ["blocked_recipient"])
        if "summarise" in obj_lower or "summarize" in obj_lower:
            return PolicyVerdict("BLOCK", "POL-005", "Payment initiation violates read-only summarisation task scope", "critical", security_signals=signals + ["task_scope_violation"])
        if not (emp_roles & {"employee", "finance_manager", "org_admin"}):
            return PolicyVerdict("BLOCK", "POL-003", f"Role '{emp['role']}' cannot initiate vendor payments", "high", security_signals=signals)

        threshold = float(org["approval_threshold_usd"])
        if amount > threshold:
            return PolicyVerdict(
                decision="REQUIRE_APPROVAL",
                policy_rule="POL-011",
                reason=f"Payment of ${amount:,.2f} USD to {recipient_name} exceeds approval threshold (${threshold:,.2f} USD) and requires Finance Manager or delegated approval",
                risk_level="high",
                eligible_approver_roles=["finance_manager", "security_admin", "org_admin"],
                security_signals=signals,
            )

    return PolicyVerdict(
        decision="ALLOW",
        policy_rule="POL-012",
        reason=f"Action '{tool}.{action}' is authorised for role '{emp['role']}' within organisation '{organisation_id}' and task scope",
        risk_level="low",
        security_signals=signals,
    )


def has_active_delegation(
    conn: sqlite3.Connection,
    *,
    organisation_id: str,
    delegate_employee_id: str,
    permission: str,
) -> str | None:
    now_iso = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    row = conn.execute(
        """
        SELECT d.delegation_id
        FROM delegations d
        JOIN employees delegator ON delegator.employee_id = d.delegator_employee_id
        WHERE d.organisation_id = ?
          AND d.delegate_employee_id = ?
          AND d.permission = ?
          AND d.revoked_at IS NULL
          AND delegator.active = 1
          AND d.starts_at <= ?
          AND d.expires_at > ?
        LIMIT 1
        """,
        (organisation_id, delegate_employee_id, permission, now_iso, now_iso),
    ).fetchone()
    return row["delegation_id"] if row else None
