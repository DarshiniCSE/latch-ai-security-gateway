# 29 — Real-World Enterprise Deployment

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Explains how LATCH would deploy and operate inside a real enterprise organisation, while strictly separating **Hackathon V1 simulations**, **possible real enterprise integrations**, and **production-grade operational controls**.

> **Honesty Rule (APPROVED):** Never claim that a simulated hackathon sandbox is a real Microsoft 365, Google Workspace, banking, or production IAM integration.

## Current Approved Information

- **Hackathon V1 Scope (APPROVED):** Runs locally on a single machine (FastAPI + SQLite + Vite React TypeScript) with four isolated stateful simulated environments (Email, File Storage, Company Database, Payment Sandbox).
- **Enterprise Blueprint (`PROPOSED` / Conceptual):** The architecture below describes how LATCH's exact same gateway boundary scales into a real organisation.

---

## Enterprise Architecture Layers & Three-Tier Comparison

| Area | 1. Hackathon V1 (Simulated / Local) | 2. Real Enterprise Integration Possibilities | 3. Additional Production Controls Needed |
| --- | --- | --- | --- |
| **Employees & Identity Providers (IdP)** | Seeded SQLite `employees` table (`employee_001`). | Okta, Microsoft Entra ID (Azure AD), Google Workspace Directory via SCIM/OIDC. | Real-time deprovisioning (kill active agent sessions immediately on employee offboarding). |
| **SSO (Single Sign-On)** | Not implemented; local session/employee selector (`OQ-005`). | OIDC / SAML 2.0 SSO issuing short-lived signed JWTs per employee session. | Hardware-backed MFA / WebAuthn step-up for human approval reviewers. |
| **Roles & Permissions** | Local deterministic role-to-action matrix in `backend/app/policies/`. | RBAC/ABAC synced from IdP groups and enterprise policy engines (OPA / AWS Cedar). | Least-privilege just-in-time (JIT) elevation, periodic access reviews, policy versioning. |
| **AI Assistants** | Single local LLM tool-calling assistant (`backend/app/agent/`). | Enterprise copilots (Slack bots, internal web assistants, IDE/MCP agents). | Per-assistant capability manifests, signed agent identities, prompt/output DLP. |
| **Agent Orchestrators** | Local Python loop in `backend/app/agent/`. | Dedicated orchestrator services (LangGraph, custom enterprise workers, MCP hosts). | Isolated per-tenant execution sandboxes, strict step/cost/rate budgets. |
| **LATCH Gateway Deployment** | Single local FastAPI process (`127.0.0.1:8000`). | Horizontally scaled stateless API gateway cluster behind internal load balancer / service mesh. | Active-active multi-AZ HA, zero-downtime policy reload, mTLS between orchestrators and gateway. |
| **Tool Adapters** | Four local Python sandboxes in `backend/app/tools/`. | Dedicated internal connectors wrapping enterprise SaaS APIs and internal microservices. | Per-connector circuit breakers, egress allowlists, strict schema validation, read/write credential split. |
| **Microsoft 365 & Google Workspace** | **Simulated only** (local Email & File sandboxes; zero real OAuth). | Microsoft Graph API (Outlook/OneDrive/SharePoint) & Google Workspace APIs (Gmail/Drive) via narrow OAuth scopes. | Delegated OBO (On-Behalf-Of) tokens scoped per request, sensitivity-label enforcement (Purview/Drive labels). |
| **Enterprise Databases** | Local SQLite simulated company database sandbox. | PostgreSQL, Snowflake, BigQuery, internal ERP read-replicas behind a query adapter. | Row-level security (RLS), column masking, parameterised query templates, read-only DB credentials. |
| **API Authentication** | Local JSON payloads (`employee_id`, `agent_id`) without mTLS. | Mutual TLS (mTLS) + short-lived signed workload JWTs (SPIFFE/SPIRE) + employee OBO tokens. | Token audience binding (`aud`), replay nonce validation, automatic key rotation. |
| **Secrets Management** | Local `.env` file (gitignored) with fake sandbox fixture keys. | HashiCorp Vault, AWS Secrets Manager, Azure Key Vault, or GCP Secret Manager. | Dynamic short-lived credentials; **agents never hold tool credentials**—only LATCH adapters fetch secrets at execution time. |
| **Network Restrictions** | Localhost loopback (`127.0.0.1`). | Private VPC subnets; orchestrator subnet has egress **only** to LLM API and LATCH Gateway. | Zero direct network route from agent subnet to databases, mail relays, or SaaS APIs (enforced via Security Groups / NetworkPolicies). |
| **Gateway Bypass Prevention** | Module boundaries + static import test (`SEC-11`) + no public tool routes. | Network-enforced zero-bypass: tool APIs accept traffic **only** from LATCH Gateway mTLS identity. | Continuous posture checks verifying no tool credentials exist in agent containers. |
| **Approval Systems** | Local SQLite `approvals` table + React Dashboard UI. | Slack/Teams interactive approval cards, Jira/ServiceNow tickets, PagerDuty/email escalation. | Dual-control (four-eyes) approval for high-value transfers, approval TTL expiration, step-up MFA. |
| **Audit Logging** | Append-only SQLite `audit_events` table. | Immutable streaming pipeline (Kafka → SIEM like Splunk/Datadog/Chronicle + WORM S3 Object Lock). | Cryptographic hash chaining, tamper-evident retention (1–7 years), compliance exports (SOC 2 / ISO 27001). |
| **Monitoring & Telemetry** | Manual dashboard refresh + `GET /health`. | Prometheus/OpenTelemetry metrics (decision rates, block spikes, policy latency, error rates). | Automated anomaly alerts (e.g., sudden spike in `BLOCK` events for one agent indicating active prompt injection). |
| **Incident Response** | Inspect audit log on local dashboard. | Automated SOAR playbooks: auto-suspend compromised `agent_id`, revoke active task tokens, alert SOC. | Forensic replay bundle preserving original `task_context`, untrusted source doc hash, and blocked proposals. |
| **Availability & Fail-Closed** | Single process; policy failure returns `BLOCK` / `500` with zero execution. | Multi-AZ gateway replicas with local policy cache so external IdP hiccups don't fail open. | Strict fail-closed invariant: if gateway or policy evaluation is unreachable, **no tool executes**. |
| **Scalability** | Single-node SQLite sufficient for local demo concurrency. | Stateless gateway pods + PostgreSQL/CockroachDB for approvals + Kafka/ClickHouse for audit logs. | Horizontal autoscaling on RPS, per-agent rate limiting, backpressure on slow downstream tools. |
| **Latency** | Local deterministic policy check (unbenchmarked; fast local Python). | Sub-50ms target budget (`PROPOSED`) for deterministic checks vs. 1–5s LLM calls. | Local in-memory policy evaluation; async audit fan-out only if durable local WAL guarantees no lost logs. |
| **Privacy & Data Handling** | Synthetic fake data only; secret redaction in audit logs (`PROPOSED`). | PII/secret scrubbing before LLM calls and before SIEM logging; data residency controls. | Enterprise zero-data-retention (ZDR) agreements with LLM providers; field-level encryption at rest. |
| **Production Operations** | Manual local start (`uvicorn` + `vite`). | CI/CD with IaC (Terraform/Helm), canary policy rollouts, shadow/audit-only policy testing mode. | Runbooks, disaster recovery drills, chaos testing of fail-closed paths. |

---

## Why Network + Credential Isolation Solves Bypass in Production

In the hackathon single-process prototype, non-bypass relies on software boundaries and automated tests (`SEC-11`). In a real enterprise deployment, bypass prevention becomes **cryptographic and network-enforced**:
1. **Agents hold zero enterprise tool credentials** (no DB passwords, no Gmail OAuth tokens, no payment API keys).
2. **Enterprise tools sit behind private network policies** that drop packets from any source IP/identity except the LATCH Gateway service mesh identity.
3. Even if an attacker achieves full prompt injection—or even compromises the agent prompt loop—they physically cannot reach enterprise tools without passing through LATCH's deterministic policy boundary.

## Decisions

- **Strict Simulation Honesty (APPROVED):** Hackathon V1 uses four local simulated environments; real enterprise integrations are explicitly documented as future production architecture.

## Constraints

- Never describe simulated local sandboxes as live Microsoft 365, Google Workspace, or banking integrations during demos or in UI copy.

## Unknowns

- None for V1 scope; production integration priorities would depend on post-hackathon deployment targets.

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Integration, Architecture, Security, Permissions, Database, Documentation.
- **Authoritative Sources:** [04-SYSTEM-ARCHITECTURE.md](./04-SYSTEM-ARCHITECTURE.md), [06-ENVIRONMENT-CATALOG.md](./06-ENVIRONMENT-CATALOG.md), [13-THREAT-MODEL.md](./13-THREAT-MODEL.md).
- **How Claims Are Verified:** Every V1 column entry matches verified repo state (`backend/app/tools/` local sandboxes, SQLite); every production/enterprise column entry is explicitly labelled as conceptual/production architecture, never as implemented code.
- **Assumptions & Unknowns:** Production latency targets and cloud vendor choices are conceptual examples (`PROPOSED`), not V1 commitments.
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [04-SYSTEM-ARCHITECTURE.md](./04-SYSTEM-ARCHITECTURE.md)
- [06-ENVIRONMENT-CATALOG.md](./06-ENVIRONMENT-CATALOG.md)
- [13-THREAT-MODEL.md](./13-THREAT-MODEL.md)
- [25-DEMO-AND-JUDGING-PLAN.md](./25-DEMO-AND-JUDGING-PLAN.md)
