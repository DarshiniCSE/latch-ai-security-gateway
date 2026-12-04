# 16 — Brand Identity

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Defines the visual identity, personality, colour direction, and logo concept for **LATCH — AI Agent Security Gateway** (dynamically assigned; see [05-TEAM-OWNERSHIP.md](./05-TEAM-OWNERSHIP.md)).

## Current Approved Information

- **Brand Name (APPROVED):** `LATCH`
- **Descriptor (APPROVED):** `AI Agent Security Gateway`
- **Brand Personality (APPROVED):**
  - Premium
  - Precise
  - Trustworthy
  - Technical
  - Calm
  - Enterprise-ready

### Proposed Light-Theme-First Palette (`PROPOSED`)

| Token | Hex | Role |
| --- | --- | --- |
| Background | `#F5F7FA` | Application canvas |
| Surface | `#FFFFFF` | Primary panels, tables, and containers |
| Primary Text | `#172033` | Headings, primary data values, table cells |
| Secondary Text | `#64748B` | Metadata, timestamps, field labels |
| Primary Blue | `#2563EB` | Primary interactive actions, active focus |
| Light Blue | `#DBEAFE` | Subtle active states, selection tints |
| Success (`ALLOW`) | `#16A34A` | Authorised & executed security state |
| Danger (`BLOCK`) | `#DC2626` | Blocked / denied security state |
| Warning (`REQUIRE_APPROVAL`) | `#D97706` | Pending human approval state |
| Border | `#E2E8F0` | Structural hairline dividers |

- **Semantic Status Rule (APPROVED):** Status colours (`#16A34A`, `#DC2626`, `#D97706`) must communicate **actual security states** (`ALLOW`, `BLOCK`, `REQUIRE_APPROVAL`), never arbitrary decoration.

### Logo Concept Direction (`PROPOSED`)
- Explore a distinctive geometric mark built around a **gate**, **controlled connection**, **mechanical latch**, or **interlocking bracket** motif (`[—]`, split gate with a lock bar).
- **Explicitly Avoid (APPROVED):** Generic AI robots, glowing brains, cliché cybersecurity shields, padlocks with circuit traces, and neon cyberpunk aesthetics.

## Decisions

- **Light-Theme-First (APPROVED):** LATCH prioritizes crisp enterprise light-mode clarity over dark-mode hacker clichés.

## Constraints

- Maintain WCAG AA contrast across all text/surface pairings and status badges.
- Keep brand messaging factual; avoid hype claims like "100% unhackable AI."

## Unknowns

- Final SVG logo selection and exact webfont pairing (`PROPOSED` — tracked as `OQ-013` in [24-OPEN-QUESTIONS.md](./24-OPEN-QUESTIONS.md)).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Branding, Frontend, Documentation.
- **Authoritative Sources:** Approved light-theme brand direction (`DEC-006`) and [17-FRONTEND-DESIGN-SYSTEM.md](./17-FRONTEND-DESIGN-SYSTEM.md).
- **How Claims Are Verified:** Colour hex tokens and logo concept direction are labelled `PROPOSED` until final visual approval; no unapproved dark-neon or cliché AI branding is introduced.
- **Assumptions & Unknowns:** Final SVG logo mark and font stack (`OQ-013`) remain `OPEN`.
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [17-FRONTEND-DESIGN-SYSTEM.md](./17-FRONTEND-DESIGN-SYSTEM.md)
- [18-AI-SLOP-AVOIDANCE-500.md](./18-AI-SLOP-AVOIDANCE-500.md)
- [05-TEAM-OWNERSHIP.md](./05-TEAM-OWNERSHIP.md)
