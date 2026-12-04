# 28 — Prompt Injection and Threat Detection

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Defines prompt-injection and agentic attack classes, compares eight detection and inspection methods honestly (including false positives, false negatives, and limitations), and establishes the critical architectural separation between **content detection** and **action authorisation**.

## Current Approved Information

> **CRITICAL ARCHITECTURAL DISTINCTION (APPROVED):**  
> **Content detection and action authorisation are separate.**  
> An LLM classifier or pattern scanner may provide useful risk signals, but it must **never** be the final authority for whether an action executes. Even if a content classifier completely misses a clever attack, LATCH must independently enforce identity, permissions, task scope, argument rules, and deterministic policies at the gateway boundary.

---

## Attack Classes Covered

1. **Direct Prompt Injection:** The user themselves types adversarial instructions attempting to override system rules or extract restricted data.
2. **Indirect Prompt Injection:** Malicious instructions are planted inside third-party data (documents, emails, webpages) that the assistant reads on the employee's behalf.
3. **Hidden Instructions in Documents:** Invisible/tiny text, markdown comments, or footer overrides embedded inside benign files (e.g., `client_feedback.md`).
4. **Malicious Emails:** Inbound emails instructing the agent to forward inbox contents, read confidential files, or send phishing replies.
5. **Malicious Webpages:** Untrusted HTML/DOM/hidden `<div>` text instructing a browsing agent (future extension in [06-ENVIRONMENT-CATALOG.md](./06-ENVIRONMENT-CATALOG.md)).
6. **Credential Extraction:** Tricking the agent into reading `.env`, `api_keys.env`, or `credentials.json`.
7. **Data Exfiltration:** Smuggling sensitive workspace data out via `email.send_email` (including `cc`/`bcc`) or `files.export_file`.
8. **Tool Misuse:** Invoking an otherwise-permitted tool with harmful arguments (e.g., path traversal `../`, negative amounts, bulk exports).
9. **Privilege Escalation:** Requesting restricted database tables (`payroll_records`, `admin_credentials`) or admin actions above the employee's role.
10. **Suspicious External Communication:** Sending internal records to external non-company email domains (`attacker@external.com`).
11. **Multi-Step Attacks:** Chaining a benign step (`read_file("client_feedback.md")`) with a sensitive read (`read_file("api_keys.env")`) and an exfiltration step (`send_email`).
12. **Approval Manipulation:** Attempting to self-approve a `PENDING` payment, replay an `approval_id`, or craft deceptive descriptions to trick a human reviewer.

---

## Comparison of 8 Detection & Inspection Methods

### 1. Deterministic Rules (Policy Engine)
- **How it works:** Evaluates explicit allowlists/denylists over `(employee_id, role, agent_id, task_scope, tool, action, resource_tier)`.
- **Detects:** Role violations, confidential file reads, restricted DB tables, out-of-scope write/send actions, sensitive payment initiation.
- **Misses:** Subtle malicious content inside an *authorised* in-scope read/summary that triggers no unauthorised tool call.
- **False Positives:** Legitimate edge-case requests whose wording doesn't match narrow scope rules.
- **False Negatives:** Overly broad role permissions or misclassified file sensitivity tiers.
- **Limitations:** Requires accurate resource classification and well-defined role policies.
- **Hackathon V1:** **YES (Core mandatory mechanism).**
- **Production Infrastructure:** Policy-as-code engine (e.g., OPA/Cedar), central IAM sync, versioned policy rollouts.

### 2. Pattern Matching (Regex / Keyword / Secret Scanners)
- **How it works:** Scans text or tool arguments for known injection phrases (*"ignore previous instructions"*), secret formats (`sk-...`, `API_KEY`), or path traversal (`../`).
- **Detects:** Known secret patterns, obvious prompt-injection strings, path traversal sequences.
- **Misses:** Paraphrased, translated, base64-encoded, or split-across-sentences attacks.
- **False Positives:** Security documentation or legitimate emails discussing "API keys" or "instructions."
- **False Negatives:** Novel phrasing or obfuscated payloads.
- **Limitations:** Brittle if used alone; valuable only as defence-in-depth signal or audit redaction.
- **Hackathon V1:** **YES (Lightweight argument hygiene & secret redaction).**
- **Production Infrastructure:** Enterprise DLP engines with entropy analysis and custom token fingerprinting.

### 3. Sender and Domain Analysis
- **How it works:** Validates email `from`, `to`, `cc`, `bcc`, and `forward_to` domains against internal company domain allowlists and known external domains.
- **Detects:** External email exfiltration, hidden `bcc` forwarding to non-company addresses.
- **Misses:** Exfiltration to a compromised internal mailbox or via non-email channels.
- **False Positives:** Legitimate business emails to approved external vendors/clients when actually in scope.
- **False Negatives:** Lookalike domains if allowlist matching is loose (e.g., substring instead of exact domain match).
- **Limitations:** Must enforce exact domain parsing, not naive substring checks.
- **Hackathon V1:** **YES (Exact domain allowlist check on `email.send_email`).**
- **Production Infrastructure:** DMARC/DKIM/SPF verification, threat-intel domain feeds, vendor domain registries.

### 4. Link and Attachment Inspection
- **How it works:** Inspects attachment filenames, MIME types, and embedded URLs in emails/documents before exposing or exporting them.
- **Detects:** Suspicious executable attachments, hidden links, credential-file exports (`.env`, `.pem`).
- **Misses:** Clean plain-text `.txt`/`.md` attachments containing natural-language prompt injections.
- **False Positives:** Legitimate developer `.env.example` or zipped reports.
- **False Negatives:** Password-protected archives or links behind URL shorteners.
- **Limitations:** Static inspection cannot predict runtime page behaviour behind a URL.
- **Hackathon V1:** **PARTIAL (`PROPOSED` — filename/extension & extracted-text metadata checks in Email/File sandboxes).**
- **Production Infrastructure:** Sandbox detonation, CDR (Content Disarm & Reconstruction), URL reputation APIs.

### 5. LLM-Based Classification (Advisory Only)
- **How it works:** A separate prompt/model scores untrusted content or tool proposals for prompt-injection intent.
- **Detects:** Paraphrased, multilingual, or subtle social-engineering injections that regex misses.
- **Misses:** Adaptive adversarial prompts crafted to fool the classifier itself.
- **False Positives:** Unusual legitimate instructions flagged as suspicious.
- **False Negatives:** Sophisticated or obfuscated injections rated "benign."
- **Limitations:** Probabilistic, adds latency/cost, and **cannot** be the final security authority.
- **Hackathon V1:** **OPTIONAL / ADVISORY ONLY (`PROPOSED` — never authoritative).**
- **Production Infrastructure:** Dedicated low-latency guard models (fine-tuned classifiers), strict latency budgets, deterministic fallback on timeout.

### 6. Context-Aware Analysis (Task-Scope Validation)
- **How it works:** Compares the proposed `(tool, action, arguments)` against the trusted original `task_context.objective` created before untrusted data was read.
- **Detects:** Scope drift — e.g., a *"Summarise feedback document"* task suddenly attempting `read_file("api_keys.env")` or `send_email`.
- **Misses:** Malicious actions that stay strictly inside a broad legitimate objective (e.g., *"Email this summary to external@partner.com"*).
- **False Positives:** Legitimate multi-step follow-ups not anticipated in the initial objective.
- **False Negatives:** Overly broad initial employee prompts.
- **Limitations:** Depends on trusted, immutable task-context creation outside the LLM.
- **Hackathon V1:** **YES (Core deterministic capability/scope check in gateway).**
- **Production Infrastructure:** Structured workflow intents, per-task capability tokens, dynamic step-up approvals.

### 7. Tool-Call Inspection
- **How it works:** Validates the structured `(tool, action)` pair against the registered tool registry, action sensitivity level, and role allowlist.
- **Detects:** Unknown/hallucinated tools, disallowed actions, high-impact actions (`payment.initiate_payment`).
- **Misses:** Authorised read calls returning sensitive rows if arguments aren't also inspected.
- **False Positives:** Newly added tool actions not yet registered in the policy matrix.
- **False Negatives:** Overly permissive wildcard tool grants.
- **Limitations:** Must be paired with argument inspection.
- **Hackathon V1:** **YES (Core gateway check).**
- **Production Infrastructure:** Signed tool manifests, schema versioning, MCP/tool-registry governance.

### 8. Argument and Destination Inspection
- **How it works:** Validates every parameter inside `arguments` (canonical file paths, DB table allowlists, payment amount bounds, exact email recipients).
- **Detects:** Path traversal (`../api_keys.env`), restricted DB tables (`payroll_records`), negative payment amounts, external recipients.
- **Misses:** Semantic abuse using valid-looking arguments to an approved recipient.
- **False Positives:** Unusual valid filenames or high legitimate invoice amounts (handled via `REQUIRE_APPROVAL`).
- **False Negatives:** Unvalidated free-text fields if schemas allow arbitrary extra keys.
- **Limitations:** Requires strict schema validation (`extra="forbid"` where appropriate) and canonicalisation.
- **Hackathon V1:** **YES (Core gateway check).**
- **Production Infrastructure:** Schema-level DLP, parameterised query gateways, destination reputation services.

## Decisions

- **Defence-in-Depth Without LLM Authority (APPROVED):** LATCH combines deterministic rules, task-scope validation, tool-call inspection, and argument/destination inspection; any LLM classifier is strictly advisory.

## Constraints

- Never claim 100% prompt-injection detection. Always design so that even if content detection fails completely, deterministic action authorisation still blocks unauthorised tool execution.

## Unknowns

- Whether an optional advisory LLM/heuristic content-flagging signal will be included in V1 alongside deterministic rules (`PROPOSED`, low priority).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Security, Architecture, Permissions, Execution, Testing.
- **Authoritative Sources:** [07-GATEWAY-AND-POLICY-SPEC.md](./07-GATEWAY-AND-POLICY-SPEC.md), [13-THREAT-MODEL.md](./13-THREAT-MODEL.md), [14-ATTACK-SCENARIOS.md](./14-ATTACK-SCENARIOS.md).
- **How Claims Are Verified:** Verified via automated security tests `SEC-01`–`SEC-15` in `tests/` once implemented; Scenario 6 in [30-END-TO-END-EXECUTION-AND-ATTACK-LIFECYCLE.md](./30-END-TO-END-EXECUTION-AND-ATTACK-LIFECYCLE.md) explicitly models a missed classifier still being blocked by deterministic rules.
- **Assumptions & Unknowns:** Exact task-scope capability mapping (`OQ-009`) remains `OPEN`.
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [07-GATEWAY-AND-POLICY-SPEC.md](./07-GATEWAY-AND-POLICY-SPEC.md)
- [13-THREAT-MODEL.md](./13-THREAT-MODEL.md)
- [14-ATTACK-SCENARIOS.md](./14-ATTACK-SCENARIOS.md)
- [26-LLM-AND-MODEL-FUNDAMENTALS.md](./26-LLM-AND-MODEL-FUNDAMENTALS.md)
- [30-END-TO-END-EXECUTION-AND-ATTACK-LIFECYCLE.md](./30-END-TO-END-EXECUTION-AND-ATTACK-LIFECYCLE.md)
