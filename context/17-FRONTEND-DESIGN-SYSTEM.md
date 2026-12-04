# 17 — Frontend Design System

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Defines the UI architecture, tokens, typography, layout hierarchy, data tables, and interaction standards for the LATCH React + TypeScript + Vite dashboard (dynamically assigned; see [05-TEAM-OWNERSHIP.md](./05-TEAM-OWNERSHIP.md)).

## Current Approved Information

### Core Design Principles (APPROVED)
- **Premium enterprise SaaS experience:** Calm, clinical precision inspired by real security consoles and developer infrastructure tools.
- **Light-theme-first:** Uses `#F5F7FA` canvas, `#FFFFFF` surfaces, and `#E2E8F0` 1px borders.
- **Strong typography & clear hierarchy:** Readable sans-serif UI font (`Inter` / system sans — `PROPOSED`) paired with crisp monospace (`JetBrains Mono` / system mono — `PROPOSED`) for `request_id`, `audit_event_id`, `approval_id`, JSON arguments, and timestamps.
- **Consistent spacing & useful information density:** 4px/8px spacing scale; high signal-to-noise ratio so reviewers can inspect security events and approval details without endless scrolling.
- **Responsive & accessible:** Keyboard navigable, visible focus rings (`#2563EB`), WCAG AA contrast, usable on laptop and smaller desktop viewports.
- **Honest live data only:** Zero fake metrics, zero meaningless decorative charts, and zero hardcoded sample rows presented as live backend telemetry. Every table and summary counter must bind directly to backend API responses (with clean empty, loading, and error states).

### Proposed Component Architecture (`PROPOSED`)
- **Top Bar / Compact Navigation:** Brand mark (`LATCH`), environment indicator (`Local Sandbox`), backend connection health indicator (`GET /health`).
- **Security Summary Strip:** Real counters from `GET /api/v1/dashboard/summary` (Total Requests, Allowed, Blocked, Pending Approvals).
- **Pending Approvals Queue:** Actionable table/drawer showing `approval_id`, `employee_id`, `agent_id`, `task_context.objective`, `tool.action`, arguments, policy reason, and working `Approve` / `Reject` controls wired to `POST /api/v1/approvals/{approval_id}/decision`.
- **Audit Event Timeline & Table:** Filterable table wired to `GET /api/v1/audit/events` with expandable detail panel for exact arguments, decision reason, `executed` state, and UTC timestamp.
- **Registered Agents View:** Clean list wired to `GET /api/v1/agents` showing bound employee, role, allowed tools, and status.

## Decisions

- **Anti-Pattern Discipline (APPROVED):** All UI components must be reviewed against [18-AI-SLOP-AVOIDANCE-500.md](./18-AI-SLOP-AVOIDANCE-500.md) before demo readiness.
- **No Unnecessary UI Libraries (APPROVED):** Prefer clean semantic CSS / CSS custom properties unless a lightweight library is explicitly approved.

## Constraints

- Frontend currently contains only the minimal Vite React TypeScript shell (`frontend/src/App.tsx`); do not build full dashboard screens until context approval is granted.

## Unknowns

- Whether to include an in-app Demo Scenario Trigger panel in the UI (`OQ-004`).
- Exact font loading strategy (local/system stack vs. Google Fonts for offline hackathon Wi-Fi resilience) (`OQ-013`).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Frontend, Branding, UI behaviour, API, Implementation.
- **Authoritative Sources:** [08-API-CONTRACT.md](./08-API-CONTRACT.md), [16-BRAND-IDENTITY.md](./16-BRAND-IDENTITY.md), [18-AI-SLOP-AVOIDANCE-500.md](./18-AI-SLOP-AVOIDANCE-500.md), and `frontend/src/` (currently minimal Vite shell — `VERIFIED`).
- **How Claims Are Verified:** Confirmed dashboard components do not exist yet; zero fake live metrics or unimplemented endpoints are assumed.
- **Assumptions & Unknowns:** In-app demo scenario trigger (`OQ-004`) and offline font loading strategy (`OQ-013`) remain `OPEN`.
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [08-API-CONTRACT.md](./08-API-CONTRACT.md)
- [16-BRAND-IDENTITY.md](./16-BRAND-IDENTITY.md)
- [18-AI-SLOP-AVOIDANCE-500.md](./18-AI-SLOP-AVOIDANCE-500.md)
- [25-DEMO-AND-JUDGING-PLAN.md](./25-DEMO-AND-JUDGING-PLAN.md)
