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

## EPIC-002: Frontend Foundation and Backend Serving

### US-003: Basic frontend sentence input flow
- [x] (DONE) Add semantic markup in `frontend/index.html` for sentence capture and submit action
- [x] (DONE) Add accessible labels, helper text, and ARIA-friendly status regions
- [x] (DONE) Implement no-op submit handling in `frontend/app.js` (prevent default, placeholder action, status updates)
- [x] (DONE) Ensure structure is ready for backend sentiment endpoint integration

### US-004: Colorful sentiment-themed styling
- [ ] (TODO) Define color tokens/palette for sentiment-inspired theme
- [ ] (TODO) Style layout container, typography, input controls, and submit button
- [ ] (TODO) Style loading/success/error status blocks
- [ ] (TODO) Add responsive rules for desktop and mobile-friendly rendering

### US-005: Serve frontend from backend (FastAPI)
- [ ] (TODO) Update `app/main.py` to mount/static serve the `frontend/` directory
- [ ] (TODO) Add route for `/` that returns the frontend page
- [ ] (TODO) Verify `frontend/styles.css` and `frontend/app.js` are accessible when served via backend
- [ ] (TODO) Validate `/` and `/health` behavior via local run/tests
