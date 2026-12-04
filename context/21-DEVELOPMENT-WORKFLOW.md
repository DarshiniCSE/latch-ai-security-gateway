# 21 — Development Workflow

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Defines the Git collaboration workflow, commit coordination rules, and contract-change procedures for the five-developer team working on `main`.

## Current Approved Information

- **Repository (VERIFIED):** `https://github.com/asvandkanakaraj/latch-ai-security-gateway.git`
- **Remote Name (VERIFIED):** `origin`
- **Active Branch (VERIFIED):** `main`
- **Branching Model (APPROVED):** Main-only collaboration. No feature branches unless explicitly approved by the project owner.

### Mandatory Collaboration Rules (APPROVED)

1. **No feature branches** unless explicitly approved.
2. **Pull latest `main`** (`git pull --rebase` or `git pull`) before starting work.
3. **Check working tree status** (`git status`) before modifying files.
4. **Coordinate task boundaries cleanly** per [05-TEAM-OWNERSHIP.md](./05-TEAM-OWNERSHIP.md) so teammates do not edit the same files simultaneously without notice.
5. **Coordinate commits and pushes** with teammates to prevent merge conflicts.
6. **Never overwrite** another developer's uncommitted work.
7. **Do not force-push** (`git push --force`) to `main`.
8. **Do not reset** (`git reset --hard`) shared work without explicit approval.
9. **Run relevant tests and builds** before committing (`uvicorn` / `pytest` for backend; `npm run build` for frontend).
10. **Update documentation** (`context/08-API-CONTRACT.md`, `context/22-IMPLEMENTATION-STATUS.md`, `context/23-DECISIONS-AND-CHANGES.md`) whenever a shared contract or architectural decision changes.
11. **Communicate breaking changes** to the team before implementing them.

## Decisions

- **Preserve `.gitignore` & Remote (APPROVED):** Never change the Git remote URL or overwrite `.gitignore` without inspecting it first.
- **No Secrets in Git (APPROVED):** `.env`, `.venv/`, `node_modules/`, and local `*.db` SQLite files remain gitignored.

## Constraints

- Do not commit real API keys, tokens, or screenshots containing secrets.

## Unknowns

- Whether the team wants a lightweight commit-message convention (e.g., `gateway: ...`, `frontend: ...`, `tools: ...`) (`PROPOSED`, low priority).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Documentation, Implementation, Testing.
- **Authoritative Sources:** Direct `git branch`, `git remote -v`, `git status` checks, `DEC-002`, and `DEC-008`.
- **How Claims Are Verified:** Verified repo remote (`origin`) and active branch (`main`) directly via Git CLI.
- **Assumptions & Unknowns:** Commit-message convention remains optional (`PROPOSED`).
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [00-CONTEXT-INDEX.md](./00-CONTEXT-INDEX.md)
- [05-TEAM-OWNERSHIP.md](./05-TEAM-OWNERSHIP.md)
- [22-IMPLEMENTATION-STATUS.md](./22-IMPLEMENTATION-STATUS.md)
- [23-DECISIONS-AND-CHANGES.md](./23-DECISIONS-AND-CHANGES.md)
