# 20 — Tech Stack & Dependencies

**Last Updated:** 2026-12-04  
**Status:** DRAFT

## Purpose

Documents the approved technology stack, verified local runtime versions, currently installed dependencies, and strict dependency hygiene rules.

## Current Approved Information

### Approved Stack (APPROVED)
- **Frontend:** React, TypeScript, Vite
- **Backend:** Python, FastAPI, Pydantic
- **Storage:** SQLite
- **AI:** LLM API with function/tool calling (policy engine strictly deterministic)

### Verified Local Environment (`VERIFIED` on 2026-12-04)
- **OS:** Windows
- **Python:** `3.14.6` (virtual environment in `backend/.venv`, gitignored)
- **Node.js:** `v25.9.0`
- **npm:** `11.12.1`

### Verified Installed Backend Dependencies (`backend/requirements.txt`)
- `fastapi>=0.115.0,<1.0.0` (installed: `0.165.1`)
- `uvicorn>=0.32.0,<1.0.0` (installed: `0.55.0`)
- `pydantic>=2.9.0,<3.0.0` (installed: `2.14.4`)

### Verified Installed Frontend Dependencies (`frontend/package.json`)
- **Dependencies:** `react` (`^19.0.0`), `react-dom` (`^19.0.0`)
- **DevDependencies:** `@types/react` (`^19.0.0`), `@types/react-dom` (`^19.0.0`), `@vitejs/plugin-react` (`^4.3.4`), `typescript` (`~5.8.0`), `vite` (`^6.2.0`)
- Audit status (`VERIFIED`): 69 packages installed, 0 vulnerabilities.

### Potential Future Dependencies (`PROPOSED` — NOT YET INSTALLED OR APPROVED)
- Backend testing: `pytest`, `httpx` (for FastAPI `TestClient`)
- Environment loading: `python-dotenv`
- LLM API client SDK (depends on `OQ-003`)
- Optional ORM: `sqlalchemy` vs. built-in `sqlite3` (depends on `OQ-007`)

## Decisions

- **Minimal Dependency Policy (APPROVED):** Do not install unnecessary packages, heavy UI frameworks, or unapproved third-party libraries.

## Constraints

- Never reference an uninstalled package as if it were already available.
- Always pin/record new Python packages in `backend/requirements.txt` and frontend packages in `frontend/package.json`.

## Unknowns

- Selected LLM SDK (`OQ-003`) and SQLite persistence library (`OQ-007`).

## Hallucination Prevention & Verification

- **Relevant Categories (from [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)):** Dependencies, Implementation, Documentation.
- **Authoritative Sources:** Direct inspection of `backend/requirements.txt`, `frontend/package.json`, and observed runtime checks (`python --version`, `node -v`, `npm -v`, `pip install`, `npm install`).
- **How Claims Are Verified:** Installed versions are `VERIFIED` from command output; uninstalled candidate libraries (`pytest`, `httpx`, `sqlalchemy`, LLM SDKs) are explicitly segregated under `PROPOSED — NOT YET INSTALLED`.
- **Assumptions & Unknowns:** Chosen LLM SDK (`OQ-003`) and SQLite persistence library (`OQ-007`) remain `OPEN`.
- **Central Policy:** [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md).

## Related Documents

- [04-SYSTEM-ARCHITECTURE.md](./04-SYSTEM-ARCHITECTURE.md)
- [19-HALLUCINATION-PREVENTION.md](./19-HALLUCINATION-PREVENTION.md)
- [22-IMPLEMENTATION-STATUS.md](./22-IMPLEMENTATION-STATUS.md)
- [24-OPEN-QUESTIONS.md](./24-OPEN-QUESTIONS.md)
