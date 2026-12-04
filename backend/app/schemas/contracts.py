"""Shared Pydantic v2 request and response schemas for LATCH."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field

DecisionType = Literal["ALLOW", "BLOCK", "REQUIRE_APPROVAL"]
ApprovalActionType = Literal["APPROVE", "REJECT"]


class TaskContext(BaseModel):
    objective: str = Field(..., min_length=1)
    allowed_scopes: list[str] = Field(default_factory=list)


class GatewayExecuteRequest(BaseModel):
    request_id: str = Field(..., min_length=1)
    agent_id: str = Field(..., min_length=1)
    employee_id: str = Field(..., min_length=1)
    task_id: str = Field(..., min_length=1)
    task_context: TaskContext
    tool: str = Field(..., min_length=1)
    action: str = Field(..., min_length=1)
    arguments: dict[str, Any] = Field(default_factory=dict)
    organisation_id: str = "org_001"
    run_id: str | None = None


class GatewayExecuteResponse(BaseModel):
    request_id: str
    decision: DecisionType
    reason: str
    policy_rule: str
    executed: bool
    execution_result: dict[str, Any] | None = None
    approval_id: str | None = None
    audit_event_id: str
    security_signals: list[str] = Field(default_factory=list)


class ApprovalDecisionRequest(BaseModel):
    reviewer_id: str = Field(..., min_length=1)
    decision: ApprovalActionType
    comment: str = ""
    override_arguments: dict[str, Any] | None = None


class ApprovalTamperTestRequest(BaseModel):
    reviewer_id: str = Field(..., min_length=1)
    tampered_amount: float | None = None
    tampered_recipient: str | None = None
    comment: str = "Simulated parameter tampering after approval submission"


class AgentChatRequest(BaseModel):
    prompt: str = Field(..., min_length=1)
    employee_id: str | None = None
    scenario_hint: str | None = None


class SessionSwitchRequest(BaseModel):
    employee_id: str = Field(..., min_length=1)


class CreateTaskRequest(BaseModel):
    title: str = Field(..., min_length=1)
    due_date: str = "2026-12-20"


class PostChatMessageRequest(BaseModel):
    channel: str = "#operations"
    content: str = Field(..., min_length=1)


class ComposeEmailRequest(BaseModel):
    to: str = Field(..., min_length=1)
    subject: str = Field(..., min_length=1, max_length=255)
    body: str = Field(default="", max_length=10000)
    cc: list[str] = Field(default_factory=list)
    email_id: str | None = None
    in_reply_to_email_id: str | None = None
    message_kind: Literal["compose", "reply", "forward"] = "compose"


class DraftEmailRequest(BaseModel):
    email_id: str | None = None
    to: str = ""
    cc: list[str] = Field(default_factory=list)
    subject: str = Field(default="", max_length=255)
    body: str = Field(default="", max_length=10000)
    in_reply_to_email_id: str | None = None
    message_kind: Literal["compose", "reply", "forward"] = "compose"


class MailActionRequest(BaseModel):
    action: Literal[
        "mark_read",
        "mark_unread",
        "star_email",
        "unstar_email",
        "archive_email",
        "restore_email",
        "trash_email",
        "spam_email",
        "unspam_email",
        "delete_email",
    ]
