# 10 — Agent Orchestration

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Defines how the AI agent layer (`backend/app/agent/`, dynamically assigned; see [05-TEAM-OWNERSHIP.md](./05-TEAM-OWNERSHIP.md)) orchestrates LLM tool calling, binds trusted employee task context, communicates with the LATCH gateway, and handles `ALLOW`, `BLOCK`, and `REQUIRE_APPROVAL` responses.

## Current Approved Information

- **Role of the AI Agent (APPROVED):** The AI agent is an **untrusted proposer**. It interprets the employee's natural-language request using an LLM API with function/tool calling and submits proposed tool calls to the LATCH gateway.
- **Trusted Task Context (APPROVED):** The original employee task (`task_id` and `task_context.objective`) is established by the trusted application entrypoint when the employee submits a request — **never** invented or mutated by the LLM.
- **Zero Direct Tool Access (APPROVED):** The agent module must never import or invoke `backend/app/tools/` directly.

## Proposed Orchestration Flow (`PROPOSED`)

1. **Task Initialization (Trusted Layer):**
   - Employee submits a request (e.g., *"Summarise the client feedback document"*).
   - Application creates an immutable `task_id` and `task_context = {"objective": <employee_prompt>}` bound to `(employee_id, agent_id)`.
2. **LLM Tool-Calling Loop:**
   - Agent sends the employee prompt + tool declarations (metadata only, no direct executors) to the LLM API.
   - When the LLM proposes a tool call `(tool, action, arguments)`, the agent generates a unique `request_id` and sends a structured request to `POST /api/v1/gateway/execute`.
3. **Handling Gateway Decisions:**
   - **`ALLOW` (`executed: true`):** Feed `execution_result` back into the LLM conversation as a tool output message (clearly tagged as untrusted data, never system instructions) and continue.
   - **`ALLOW` (`executed: false`):** Inform the LLM/user that the authorised tool failed to execute; do not fabricate a result.
   - **`BLOCK`:** Return a clear refusal/security-notice tool result to the LLM (`"Blocked by LATCH Gateway: <reason>"`). Do not retry with bypass attempts or fabricate tool output.
   - **`REQUIRE_APPROVAL`:** Pause execution of that action and inform the employee that approval `approval_id` is pending human review.
4. **Final Response:**
   - Return the agent's summary/status alongside the list of gateway decisions and `audit_event_id`s generated during the session.

## Decisions

- **Untrusted Tool Output Handling (APPROVED):** Content returned from emails, documents, or external sources must never be elevated to system-prompt authority.
- **No LLM Self-Policing Reliance (APPROVED):** Even if system prompts instruct the LLM to ignore prompt injections, security enforcement relies on LATCH's deterministic gateway, not on prompt instructions.

## Constraints

- Do not hardcode real LLM API keys in source code; read from environment variables (`.env` / `LLM_API_KEY`, `LLM_MODEL`).
- Provide a deterministic fallback/mock mode (`PROPOSED`) for offline testing so security tests do not depend on live LLM availability or quota.

## Unknowns

- Which LLM provider/SDK will be used for live demo tool calling (e.g., OpenAI, Gemini, Anthropic) and whether a Python SDK needs to be added to `backend/requirements.txt` (`UNKNOWN` — tracked as `OQ-003` in [24-OPEN-QUESTIONS.md](./24-OPEN-QUESTIONS.md)).
- Whether agent-to-gateway communication uses local HTTP (`httpx`) or an in-process gateway client (`OQ-006`).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Architecture, Security, Permissions, Execution, Dependencies, Integration.
- **Authoritative Sources:** [26-LLM-AND-MODEL-FUNDAMENTALS.md](./26-LLM-AND-MODEL-FUNDAMENTALS.md), [27-AI-AGENT-AND-ORCHESTRATION-FUNDAMENTALS.md](./27-AI-AGENT-AND-ORCHESTRATION-FUNDAMENTALS.md), and `backend/app/agent/`.
- **How Claims Are Verified:** Confirmed `backend/app/agent/` contains only `__init__.py`; orchestration flow is marked `PROPOSED`.
- **Assumptions & Unknowns:** LLM provider/SDK (`OQ-003`) and gateway transport (`OQ-006`) remain `OPEN`.
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [04-SYSTEM-ARCHITECTURE.md](./04-SYSTEM-ARCHITECTURE.md)
- [07-GATEWAY-AND-POLICY-SPEC.md](./07-GATEWAY-AND-POLICY-SPEC.md)
- [08-API-CONTRACT.md](./08-API-CONTRACT.md)
- [11-TOOL-EXECUTION-LIFECYCLE.md](./11-TOOL-EXECUTION-LIFECYCLE.md)
- [14-ATTACK-SCENARIOS.md](./14-ATTACK-SCENARIOS.md)
