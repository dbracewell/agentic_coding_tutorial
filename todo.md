# TODO

## EPIC-001: Project Scaffolding

### US-001: Project skeleton and directory structure
- [x] (DONE) Create directories: `app/`, `app/api/`, `app/services/`, `app/models/`, `frontend/`, `tests/`, `epics/`
- [x] (DONE) Add starter files: `app/main.py`, `frontend/index.html`, `frontend/styles.css`, `frontend/app.js`, `tests/__init__.py`
- [x] (DONE) Add package markers where needed (e.g., `app/__init__.py`)
- [x] (DONE) Verify structure aligns with `AGENTS.md`

### US-002: uv + dependencies + FastAPI health check
- [x] (DONE) Initialize project with uv using Python 3.13
- [x] (DONE) Add dependencies: `fastapi`, `uvicorn`, `transformers`, `torch`
- [x] (DONE) Add dev dependency: `pytest` (optional)
- [x] (DONE) Implement minimal FastAPI app in `app/main.py`
- [x] (DONE) Add `GET /health` endpoint returning HTTP 200 + JSON status
- [x] (DONE) Validate app startup and `/health` endpoint response
