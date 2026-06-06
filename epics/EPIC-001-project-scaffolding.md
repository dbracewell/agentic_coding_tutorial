# EPIC-001: Project Scaffolding

## Epic Goal
Establish a clean, production-ready starting point for the sentiment web app by creating the project structure, initializing the Python environment with uv + Python 3.13, installing core dependencies, and bootstrapping a FastAPI app with a health check endpoint.

## Scope
1. Build out the directory structure.
2. Initialize uv with Python 3.13.
3. Add required libraries from `AGENTS.md`.
4. Create a basic FastAPI app with a health check endpoint.

## User Stories

### US-001: As a developer, I want a consistent project skeleton so that implementation work is organized and scalable.
**Acceptance Criteria**
- Required project directories and starter files are created.
- Directory structure aligns with `AGENTS.md` recommendations.
- The structure is committed and documented.

**Tasks**
- Create directories: `app/`, `app/api/`, `app/services/`, `app/models/`, `frontend/`, `tests/`, `epics/`.
- Add starter files:
  - `app/main.py`
  - `frontend/index.html`
  - `frontend/styles.css`
  - `frontend/app.js`
  - `tests/__init__.py`
- Add package markers where needed (e.g., `app/__init__.py`).

---

### US-002: As a developer, I want environment and dependency setup so that the app is reproducible and ready for local development.
**Acceptance Criteria**
- Project is initialized with uv and Python 3.13.
- Required core libraries are installed and tracked.
- A FastAPI app starts successfully and exposes `/health`.
- `/health` returns HTTP 200 with a simple JSON payload.

**Tasks**
- Initialize project with uv targeting Python 3.13.
- Add backend/ML dependencies from stack requirements:
  - `fastapi`
  - `uvicorn`
  - `transformers`
  - `torch`
  - (optional dev dependency) `pytest`
- Implement minimal FastAPI app in `app/main.py`.
- Add `GET /health` endpoint returning e.g. `{ "status": "ok" }`.
- Validate app startup and endpoint response locally.

## Definition of Done
- Both user stories are fully completed.
- All tasks are marked done in `todo.md`.
- Relevant tests/checks pass.
- User confirms completion of the in-progress story before merge.
