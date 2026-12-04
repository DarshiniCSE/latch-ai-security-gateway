# Context References

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Stores original, unmodified reference artifacts (such as the official Clash of Commits 2026 `CYB-02` problem statement PDF, judging rubrics, or exported snapshots).

## Current Approved Information

- Markdown files in `context/` are the canonical editable project documentation.
- PDFs belong in this folder only when preserving an original external source document or a deliberate exported snapshot.

## Decisions

- Do not generate a PDF copy of every Markdown document.

## Constraints

- Never commit real secrets, credentials, or private personal data into `context/references/`.

## Unknowns

- Official `CYB-02` problem statement PDF/document has not yet been placed here (`OQ-001`).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](../19-HALLUCINATION-PREVENTION.md)):** Documentation.
- **Authoritative Sources:** Original external files placed directly in `context/references/`.
- **How Claims Are Verified:** Confirmed `context/references/` currently contains only this `README.md` (no official `CYB-02` PDF has been added yet).
- **Assumptions & Unknowns:** Official `CYB-02` reference document (`OQ-001`) is `UNKNOWN`.
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](../19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [../00-CONTEXT-INDEX.md](../00-CONTEXT-INDEX.md)
- [../02-OFFICIAL-PROBLEM-STATEMENT.md](../02-OFFICIAL-PROBLEM-STATEMENT.md)
