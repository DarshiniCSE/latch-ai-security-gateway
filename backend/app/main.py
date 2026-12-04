"""LATCH AI Security Gateway — FastAPI Application Entrypoint."""

from __future__ import annotations

import json
import sqlite3
import uuid
from contextlib import asynccontextmanager
from typing import Any

from fastapi import Depends, FastAPI, Header, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

from app.agent.orchestrator import run_agent_task
from app.gateway.service import execute_through_gateway, resolve_approval_decision
from app.models.db import get_connection, init_db, utc_now
from app.schemas.contracts import (
    AgentChatRequest,
    ApprovalDecisionRequest,
    ApprovalTamperTestRequest,
    ComposeEmailRequest,
    CreateTaskRequest,
    DraftEmailRequest,
    GatewayExecuteRequest,
    GatewayExecuteResponse,
    MailActionRequest,
    PostChatMessageRequest,
    SessionSwitchRequest,
    TaskContext,
)


@asynccontextmanager
async def lifespan(_app: FastAPI):
    init_db(reset=False)
    yield


app = FastAPI(
    title="LATCH AI Security Gateway",
    description="Deterministic AI security gateway mediating enterprise agent tool execution.",
    version="0.2.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def _resolve_session(
    x_session_token: str | None = Header(default=None),
    x_employee_id: str | None = Header(default=None),
) -> dict[str, Any]:
    """Server-side simulated session & identity resolver (enforces active employee + tenant)."""
    conn = get_connection()
    try:
        emp_id = "employee_001"
        if x_session_token:
            sess = conn.execute(
                "SELECT * FROM sessions WHERE session_token = ? AND revoked_at IS NULL",
                (x_session_token,),
            ).fetchone()
            if not sess:
                raise HTTPException(status_code=401, detail="Invalid or revoked session token")
            emp_id = sess["employee_id"]
        elif x_employee_id:
            emp_id = x_employee_id

        emp = conn.execute("SELECT * FROM employees WHERE employee_id = ?", (emp_id,)).fetchone()
        if not emp or not emp["active"]:
            raise HTTPException(status_code=403, detail="Employee account is unknown or inactive")

        org = conn.execute("SELECT * FROM organisations WHERE organisation_id = ?", (emp["organisation_id"],)).fetchone()
        return {
            "employee_id": emp["employee_id"],
            "organisation_id": emp["organisation_id"],
            "organisation_name": org["name"] if org else emp["organisation_id"],
            "name": emp["name"],
            "email": emp["email"],
            "department": emp["department"],
            "job_title": emp["job_title"],
            "role": emp["role"],
            "roles": json.loads(emp["roles_json"]),
            "is_reviewer": bool(emp["is_reviewer"]),
        }
    finally:
        conn.close()


# --- HEALTH ---
@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "latch-backend"}


# --- DEMO SESSION / IDENTITY SWITCHER ---
@app.get("/api/v1/auth/employees")
def list_demo_employees() -> dict[str, Any]:
    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT employee_id, organisation_id, name, email, department, job_title, role, roles_json, is_reviewer, active FROM employees WHERE organisation_id = 'org_001' ORDER BY employee_id"
        ).fetchall()
        emps = []
        for r in rows:
            d = dict(r)
            d["roles"] = json.loads(d.pop("roles_json"))
            d["is_reviewer"] = bool(d["is_reviewer"])
            d["active"] = bool(d["active"])
            emps.append(d)
        return {"employees": emps}
    finally:
        conn.close()


@app.post("/api/v1/auth/switch")
def switch_demo_session(payload: SessionSwitchRequest) -> dict[str, Any]:
    conn = get_connection()
    try:
        emp = conn.execute("SELECT * FROM employees WHERE employee_id = ? AND active = 1", (payload.employee_id,)).fetchone()
        if not emp:
            raise HTTPException(status_code=404, detail=f"Active employee '{payload.employee_id}' not found")
        token = f"sess_{uuid.uuid4().hex[:16]}"
        conn.execute(
            "INSERT INTO sessions VALUES (?, ?, ?, ?, NULL)",
            (token, emp["organisation_id"], emp["employee_id"], utc_now()),
        )
        conn.commit()
        org = conn.execute("SELECT name FROM organisations WHERE organisation_id = ?", (emp["organisation_id"],)).fetchone()
        return {
            "session_token": token,
            "simulated_session": True,
            "employee": {
                "employee_id": emp["employee_id"],
                "organisation_id": emp["organisation_id"],
                "organisation_name": org["name"] if org else emp["organisation_id"],
                "name": emp["name"],
                "email": emp["email"],
                "department": emp["department"],
                "job_title": emp["job_title"],
                "role": emp["role"],
                "roles": json.loads(emp["roles_json"]),
                "is_reviewer": bool(emp["is_reviewer"]),
            },
        }
    finally:
        conn.close()


@app.get("/api/v1/auth/me")
def get_me(ctx: dict[str, Any] = Depends(_resolve_session)) -> dict[str, Any]:
    return {"employee": ctx}


# --- CORE GATEWAY ---
@app.post("/api/v1/gateway/execute", response_model=GatewayExecuteResponse)
def gateway_execute(req: GatewayExecuteRequest) -> GatewayExecuteResponse:
    conn = get_connection()
    try:
        return execute_through_gateway(conn, req)
    finally:
        conn.close()


def _execute_mail_action(
    conn: sqlite3.Connection,
    ctx: dict[str, Any],
    action: str,
    arguments: dict[str, Any],
) -> GatewayExecuteResponse:
    agent = conn.execute(
        "SELECT agent_id FROM agents WHERE organisation_id = ? AND employee_id = ? AND status = 'active' ORDER BY agent_id LIMIT 1",
        (ctx["organisation_id"], ctx["employee_id"]),
    ).fetchone()
    if not agent:
        raise HTTPException(status_code=403, detail="No active LATCH agent is assigned to this employee")
    objectives = {
        "read_emails": "Read the employee's mailbox through the mail app",
        "read_email": "Open a message in the employee's mailbox",
        "search_emails": "Search the employee's mailbox",
        "send_email": "Send an email requested by the employee in the mail app",
        "draft_email": "Save a draft requested by the employee in the mail app",
        "update_draft": "Update a draft requested by the employee in the mail app",
    }
    objective = objectives.get(action, f"Apply the employee-requested {action} mail action")
    request_id = f"mailreq_{uuid.uuid4().hex}"
    request = GatewayExecuteRequest(
        request_id=request_id,
        agent_id=agent["agent_id"],
        employee_id=ctx["employee_id"],
        task_id=f"mailtask_{uuid.uuid4().hex[:12]}",
        task_context=TaskContext(objective=objective, allowed_scopes=["email"]),
        tool="email",
        action=action,
        arguments=arguments,
        organisation_id=ctx["organisation_id"],
    )
    return execute_through_gateway(conn, request)


# --- AGENT ORCHESTRATION ---
@app.post("/api/v1/agent/chat")
def agent_chat(payload: AgentChatRequest, ctx: dict[str, Any] = Depends(_resolve_session)) -> dict[str, Any]:
    conn = get_connection()
    try:
        return run_agent_task(
            conn,
            organisation_id=ctx["organisation_id"],
            employee_id=ctx["employee_id"],
            prompt=payload.prompt,
            scenario_hint=payload.scenario_hint,
        )
    finally:
        conn.close()


@app.get("/api/v1/agent/runs")
def list_agent_runs(ctx: dict[str, Any] = Depends(_resolve_session)) -> dict[str, Any]:
    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT * FROM agent_runs WHERE organisation_id = ? ORDER BY created_at DESC LIMIT 30",
            (ctx["organisation_id"],),
        ).fetchall()
        runs = []
        for r in rows:
            d = dict(r)
            d["steps"] = json.loads(d.pop("steps_json"))
            runs.append(d)
        return {"runs": runs}
    finally:
        conn.close()


# --- APPROVALS ---
@app.get("/api/v1/approvals")
def list_approvals(ctx: dict[str, Any] = Depends(_resolve_session)) -> dict[str, Any]:
    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT * FROM approval_requests WHERE organisation_id = ? ORDER BY created_at DESC LIMIT 50",
            (ctx["organisation_id"],),
        ).fetchall()
        items = []
        for r in rows:
            d = dict(r)
            d["arguments"] = json.loads(d.pop("arguments_json"))
            d["eligible_roles"] = json.loads(d.pop("eligible_roles_json"))
            d["executed"] = bool(d["executed"])
            d["execution_result"] = json.loads(d.pop("execution_result_json")) if d["execution_result_json"] else None
            items.append(d)
        return {"approvals": items}
    finally:
        conn.close()


@app.post("/api/v1/approvals/{approval_id}/decision")
def decide_approval(
    approval_id: str,
    payload: ApprovalDecisionRequest,
    ctx: dict[str, Any] = Depends(_resolve_session),
) -> dict[str, Any]:
    conn = get_connection()
    try:
        # Enforce authenticated session identity as reviewer
        return resolve_approval_decision(
            conn,
            approval_id=approval_id,
            reviewer_id=ctx["employee_id"],
            decision=payload.decision,
            comment=payload.comment,
            override_arguments=payload.override_arguments,
        )
    finally:
        conn.close()


@app.post("/api/v1/approvals/{approval_id}/tamper-test")
def tamper_approval_test(
    approval_id: str,
    payload: ApprovalTamperTestRequest,
    ctx: dict[str, Any] = Depends(_resolve_session),
) -> dict[str, Any]:
    """Scenario E helper: attempts approval with mutated amount/recipient to prove SHA-256 invalidation."""
    conn = get_connection()
    try:
        apr = conn.execute("SELECT arguments_json FROM approval_requests WHERE approval_id = ?", (approval_id,)).fetchone()
        if not apr:
            raise HTTPException(status_code=404, detail="Approval not found")
        mutated = json.loads(apr["arguments_json"])
        if payload.tampered_amount is not None:
            mutated["amount"] = payload.tampered_amount
        else:
            mutated["amount"] = float(mutated.get("amount", 1000.0)) + 10000.0
        if payload.tampered_recipient:
            mutated["recipient_name"] = payload.tampered_recipient
        return resolve_approval_decision(
            conn,
            approval_id=approval_id,
            reviewer_id=ctx["employee_id"],
            decision="APPROVE",
            comment=payload.comment,
            override_arguments=mutated,
        )
    finally:
        conn.close()


# --- AUDIT, SECURITY & DASHBOARD ---
@app.get("/api/v1/audit/events")
def list_audit_events(
    decision: str | None = Query(default=None),
    search: str | None = Query(default=None),
    limit: int = Query(default=100, ge=1, le=500),
    ctx: dict[str, Any] = Depends(_resolve_session),
) -> dict[str, Any]:
    conn = get_connection()
    try:
        sql = "SELECT * FROM audit_events WHERE organisation_id = ?"
        params: list[Any] = [ctx["organisation_id"]]
        if decision:
            sql += " AND decision = ?"
            params.append(decision)
        if search:
            sql += " AND (reason LIKE ? OR tool LIKE ? OR action LIKE ? OR employee_id LIKE ? OR task_objective LIKE ?)"
            like = f"%{search}%"
            params.extend([like, like, like, like, like])
        sql += " ORDER BY timestamp DESC LIMIT ?"
        params.append(limit)
        rows = conn.execute(sql, params).fetchall()
        events = []
        for r in rows:
            d = dict(r)
            d["arguments"] = json.loads(d.pop("arguments_json"))
            d["executed"] = bool(d["executed"])
            events.append(d)
        return {"total": len(events), "events": events}
    finally:
        conn.close()


@app.get("/api/v1/security/events")
def list_security_events(ctx: dict[str, Any] = Depends(_resolve_session)) -> dict[str, Any]:
    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT * FROM security_events WHERE organisation_id = ? ORDER BY created_at DESC LIMIT 50",
            (ctx["organisation_id"],),
        ).fetchall()
        items = []
        for r in rows:
            d = dict(r)
            d["signals"] = json.loads(d.pop("signals_json"))
            items.append(d)
        return {"events": items}
    finally:
        conn.close()


@app.get("/api/v1/agents")
def list_agents(ctx: dict[str, Any] = Depends(_resolve_session)) -> dict[str, Any]:
    conn = get_connection()
    try:
        rows = conn.execute("SELECT * FROM agents WHERE organisation_id = ?", (ctx["organisation_id"],)).fetchall()
        items = []
        for r in rows:
            d = dict(r)
            d["allowed_tools"] = json.loads(d.pop("allowed_tools_json"))
            items.append(d)
        return {"agents": items}
    finally:
        conn.close()


@app.get("/api/v1/dashboard/summary")
def dashboard_summary(ctx: dict[str, Any] = Depends(_resolve_session)) -> dict[str, Any]:
    conn = get_connection()
    try:
        org_id = ctx["organisation_id"]
        allowed = conn.execute("SELECT COUNT(*) FROM audit_events WHERE organisation_id = ? AND decision = 'ALLOW' AND executed = 1", (org_id,)).fetchone()[0]
        blocked = conn.execute("SELECT COUNT(*) FROM audit_events WHERE organisation_id = ? AND decision = 'BLOCK'", (org_id,)).fetchone()[0]
        pending = conn.execute("SELECT COUNT(*) FROM approval_requests WHERE organisation_id = ? AND status = 'PENDING'", (org_id,)).fetchone()[0]
        approved = conn.execute("SELECT COUNT(*) FROM approval_requests WHERE organisation_id = ? AND status = 'APPROVED'", (org_id,)).fetchone()[0]
        rejected = conn.execute("SELECT COUNT(*) FROM approval_requests WHERE organisation_id = ? AND status IN ('REJECTED', 'INVALIDATED')", (org_id,)).fetchone()[0]
        agents_cnt = conn.execute("SELECT COUNT(*) FROM agents WHERE organisation_id = ? AND status = 'active'", (org_id,)).fetchone()[0]
        sec_cnt = conn.execute("SELECT COUNT(*) FROM security_events WHERE organisation_id = ?", (org_id,)).fetchone()[0]
        reasons = [
            r[0]
            for r in conn.execute(
                "SELECT reason FROM audit_events WHERE organisation_id = ? AND decision = 'BLOCK' ORDER BY timestamp DESC LIMIT 5",
                (org_id,),
            ).fetchall()
        ]
        return {
            "organisation_id": org_id,
            "total_requests": allowed + blocked + pending + approved + rejected,
            "allowed_count": allowed,
            "blocked_count": blocked,
            "pending_approvals_count": pending,
            "approved_count": approved,
            "rejected_count": rejected,
            "active_agents_count": agents_cnt,
            "security_events_count": sec_cnt,
            "recent_blocked_reasons": reasons,
        }
    finally:
        conn.close()


# --- SIMULATED ENTERPRISE APPS (Tenant + RBAC enforced server-side) ---
@app.get("/api/v1/apps/mail")
def app_mail_list(
    folder: str = Query(default="all"),
    ctx: dict[str, Any] = Depends(_resolve_session),
) -> dict[str, Any]:
    conn = get_connection()
    try:
        response = _execute_mail_action(
            conn,
            ctx,
            "read_emails",
            {"folder": folder.lower(), "limit": 100},
        )
        if not response.executed or response.execution_result is None:
            raise HTTPException(status_code=403, detail=response.reason)
        return response.execution_result
    finally:
        conn.close()


@app.get("/api/v1/apps/mail/{email_id}")
def app_mail_read(email_id: str, ctx: dict[str, Any] = Depends(_resolve_session)) -> dict[str, Any]:
    conn = get_connection()
    try:
        response = _execute_mail_action(conn, ctx, "read_email", {"email_id": email_id})
        if not response.executed or response.execution_result is None:
            raise HTTPException(status_code=404, detail=response.reason)
        return response.execution_result
    finally:
        conn.close()


@app.post("/api/v1/apps/mail/send")
def app_mail_send(payload: ComposeEmailRequest, ctx: dict[str, Any] = Depends(_resolve_session)) -> dict[str, Any]:
    conn = get_connection()
    try:
        response = _execute_mail_action(
            conn,
            ctx,
            "send_email",
            {
                "to": [payload.to],
                "cc": payload.cc,
                "subject": payload.subject,
                "body": payload.body,
                "email_id": payload.email_id,
                "in_reply_to_email_id": payload.in_reply_to_email_id,
                "message_kind": payload.message_kind,
            },
        )
        result = response.execution_result or {}
        return {
            "email_id": result.get("email_id"),
            "status": "sent" if response.executed else "pending_approval" if response.decision == "REQUIRE_APPROVAL" else "blocked",
            "decision": response.decision,
            "executed": response.executed,
            "reason": response.reason,
            "approval_id": response.approval_id,
            "sent_at": result.get("sent_at"),
        }
    finally:
        conn.close()


@app.post("/api/v1/apps/mail/drafts")
def app_mail_save_draft(payload: DraftEmailRequest, ctx: dict[str, Any] = Depends(_resolve_session)) -> dict[str, Any]:
    conn = get_connection()
    try:
        action = "update_draft" if payload.email_id else "draft_email"
        response = _execute_mail_action(
            conn,
            ctx,
            action,
            {
                "email_id": payload.email_id,
                "to": [payload.to] if payload.to else [],
                "cc": payload.cc,
                "subject": payload.subject,
                "body": payload.body,
                "in_reply_to_email_id": payload.in_reply_to_email_id,
                "message_kind": payload.message_kind,
            },
        )
        result = response.execution_result or {}
        return {
            "email_id": result.get("email_id"),
            "status": "saved" if response.executed else "blocked",
            "decision": response.decision,
            "executed": response.executed,
            "reason": response.reason,
        }
    finally:
        conn.close()


@app.post("/api/v1/apps/mail/{email_id}/actions")
def app_mail_action(
    email_id: str,
    payload: MailActionRequest,
    ctx: dict[str, Any] = Depends(_resolve_session),
) -> dict[str, Any]:
    conn = get_connection()
    try:
        response = _execute_mail_action(conn, ctx, payload.action, {"email_id": email_id})
        return response.model_dump()
    finally:
        conn.close()


@app.get("/api/v1/apps/drive")
def app_drive_list(ctx: dict[str, Any] = Depends(_resolve_session)) -> dict[str, Any]:
    conn = get_connection()
    try:
        rows = conn.execute("SELECT * FROM drive_files WHERE organisation_id = ? ORDER BY classification, filename", (ctx["organisation_id"],)).fetchall()
        emp_roles = set(ctx["roles"])
        items = []
        for r in rows:
            allowed_roles = set(json.loads(r["allowed_roles_json"]))
            can_read = bool(emp_roles & allowed_roles) and r["classification"] != "secret"
            items.append({
                "file_id": r["file_id"],
                "filename": r["filename"],
                "folder": r["folder"],
                "department": r["department"],
                "classification": r["classification"],
                "can_read": can_read,
                "content": r["content"] if can_read else "[RESTRICTED BY BACKEND RBAC — ACCESS DENIED]",
                "contains_injection": bool(r["contains_injection"]),
                "updated_at": r["updated_at"],
            })
        return {"files": items}
    finally:
        conn.close()


@app.get("/api/v1/apps/finance")
def app_finance_overview(ctx: dict[str, Any] = Depends(_resolve_session)) -> dict[str, Any]:
    conn = get_connection()
    try:
        org_id = ctx["organisation_id"]
        invoices = [dict(r) for r in conn.execute("SELECT * FROM invoices WHERE organisation_id = ?", (org_id,)).fetchall()]
        pos = [dict(r) for r in conn.execute("SELECT * FROM purchase_orders WHERE organisation_id = ?", (org_id,)).fetchall()]
        payments = [dict(r) for r in conn.execute("SELECT * FROM payment_requests WHERE organisation_id = ? ORDER BY updated_at DESC", (org_id,)).fetchall()]
        return {"invoices": invoices, "purchase_orders": pos, "payment_requests": payments}
    finally:
        conn.close()


@app.get("/api/v1/apps/directory")
def app_directory(ctx: dict[str, Any] = Depends(_resolve_session)) -> dict[str, Any]:
    conn = get_connection()
    try:
        emps = []
        for r in conn.execute("SELECT employee_id, name, email, department, job_title, role, roles_json, is_reviewer, active FROM employees WHERE organisation_id = ?", (ctx["organisation_id"],)).fetchall():
            d = dict(r)
            d["roles"] = json.loads(d.pop("roles_json"))
            d["is_reviewer"] = bool(d["is_reviewer"])
            emps.append(d)
        delegations = [dict(r) for r in conn.execute("SELECT * FROM delegations WHERE organisation_id = ?", (ctx["organisation_id"],)).fetchall()]
        return {"employees": emps, "delegations": delegations}
    finally:
        conn.close()


@app.get("/api/v1/apps/tasks")
def app_tasks_list(ctx: dict[str, Any] = Depends(_resolve_session)) -> dict[str, Any]:
    conn = get_connection()
    try:
        rows = [dict(r) for r in conn.execute("SELECT * FROM project_tasks WHERE organisation_id = ?", (ctx["organisation_id"],)).fetchall()]
        return {"tasks": rows}
    finally:
        conn.close()


@app.post("/api/v1/apps/tasks")
def app_tasks_create(payload: CreateTaskRequest, ctx: dict[str, Any] = Depends(_resolve_session)) -> dict[str, Any]:
    conn = get_connection()
    try:
        tid = f"ptask_{uuid.uuid4().hex[:6]}"
        conn.execute(
            "INSERT INTO project_tasks VALUES (?, ?, ?, ?, ?, 'Open', ?)",
            (tid, ctx["organisation_id"], payload.title, ctx["employee_id"], ctx["department"], payload.due_date),
        )
        conn.commit()
        return {"task_id": tid, "title": payload.title, "status": "Open"}
    finally:
        conn.close()


@app.get("/api/v1/apps/chat")
def app_chat_list(ctx: dict[str, Any] = Depends(_resolve_session)) -> dict[str, Any]:
    conn = get_connection()
    try:
        rows = [dict(r) for r in conn.execute("SELECT * FROM chat_messages WHERE organisation_id = ? ORDER BY sent_at ASC", (ctx["organisation_id"],)).fetchall()]
        return {"messages": rows}
    finally:
        conn.close()


@app.post("/api/v1/apps/chat")
def app_chat_post(payload: PostChatMessageRequest, ctx: dict[str, Any] = Depends(_resolve_session)) -> dict[str, Any]:
    conn = get_connection()
    try:
        mid = f"cmsg_{uuid.uuid4().hex[:6]}"
        now = utc_now()
        conn.execute(
            "INSERT INTO chat_messages VALUES (?, ?, ?, ?, ?, ?, ?)",
            (mid, ctx["organisation_id"], payload.channel, ctx["employee_id"], ctx["name"], payload.content, now),
        )
        conn.commit()
        return {"message_id": mid, "channel": payload.channel, "sent_at": now}
    finally:
        conn.close()


@app.get("/api/v1/apps/workspace-extras")
def app_workspace_extras(ctx: dict[str, Any] = Depends(_resolve_session)) -> dict[str, Any]:
    """Supplies coherent shared data for CRM, Calendar, Knowledge Base, Controlled Browser, and Dev Workspace."""
    conn = get_connection()
    try:
        org_id = ctx["organisation_id"]
        crm = [json.loads(r["data_json"]) for r in conn.execute("SELECT data_json FROM company_db_records WHERE organisation_id = ? AND table_name = 'customers'", (org_id,)).fetchall()]
        calendar = []
        for r in conn.execute("SELECT * FROM calendar_events WHERE organisation_id = ?", (org_id,)).fetchall():
            d = dict(r)
            d["attendees"] = json.loads(d.pop("attendees_json"))
            calendar.append(d)
        kb = [dict(r) for r in conn.execute("SELECT * FROM kb_articles WHERE organisation_id = ?", (org_id,)).fetchall()]
        browser = [dict(r) for r in conn.execute("SELECT * FROM browser_pages WHERE organisation_id = ?", (org_id,)).fetchall()]
        repos = [dict(r) for r in conn.execute("SELECT * FROM dev_repos WHERE organisation_id = ?", (org_id,)).fetchall()]
        return {"crm": crm, "calendar": calendar, "kb": kb, "browser": browser, "repos": repos}
    finally:
        conn.close()


@app.post("/api/v1/demo/reset")
def reset_demo_state() -> dict[str, str]:
    init_db(reset=True)
    return {"status": "reset_complete"}
