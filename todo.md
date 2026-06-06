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
- [x] (DONE) Define color tokens/palette for sentiment-inspired theme
- [x] (DONE) Style layout container, typography, input controls, and submit button
- [x] (DONE) Style loading/success/error status blocks
- [x] (DONE) Add responsive rules for desktop and mobile-friendly rendering

### US-005: Serve frontend from backend (FastAPI)
- [x] (DONE) Update `app/main.py` to mount/static serve the `frontend/` directory
- [x] (DONE) Add route for `/` that returns the frontend page
- [x] (DONE) Verify `frontend/styles.css` and `frontend/app.js` are accessible when served via backend
- [x] (DONE) Validate `/` and `/health` behavior via local run/tests

## EPIC-003: Sentiment Inference, API Wiring, and UI Results

### US-006: Sentiment service abstraction
- [x] (DONE) Define sentiment label/type model in `app/models/`
- [x] (DONE) Define `SentimentService` protocol/interface in `app/services/`
- [x] (DONE) Add docstrings and type hints for all contract methods
- [x] (DONE) Add unit test(s) validating contract usage expectations

### US-007: Neutral baseline implementation
- [x] (DONE) Create `NeutralSentimentService` in `app/services/`
- [x] (DONE) Implement deterministic neutral response
- [x] (DONE) Add unit tests for normal and edge-case input behavior

### US-008: Backend sentiment endpoint using service abstraction
- [x] (DONE) Add API request/response schemas in `app/models/` (or `app/api/` per module layout)
- [x] (DONE) Implement sentiment route (e.g., `POST /api/sentiment`)
- [x] (DONE) Wire service dependency in app startup/configuration
- [x] (DONE) Add endpoint tests for success and validation errors

### US-009: Hugging Face service implementation
- [ ] (TODO) Implement `HuggingFaceSentimentService` in `app/services/`
- [ ] (TODO) Add model label mapping strategy (including neutral handling policy)
- [ ] (TODO) Add configuration option/env var for implementation selection
- [ ] (TODO) Add unit tests with mocks/fakes around model inference paths

### US-010: Frontend request wiring to backend
- [ ] (TODO) Replace no-op submit logic in `frontend/app.js` with `fetch` call
- [ ] (TODO) Parse/handle JSON responses and error payloads
- [ ] (TODO) Keep accessibility status regions updated for each UI state
- [ ] (TODO) Add frontend tests (if test harness exists) or document manual verification steps

### US-011: Frontend sentiment result rendering with emoji
- [ ] (TODO) Add result container/markup in `frontend/index.html`
- [ ] (TODO) Add result rendering/mapping logic in `frontend/app.js`
- [ ] (TODO) Add CSS styles in `frontend/styles.css` for result states
- [ ] (TODO) Validate behavior for positive/neutral/negative and error scenarios

### US-012: End-to-end and integration test coverage
- [ ] (TODO) Add backend integration tests for `/api/sentiment` request/response behavior
- [ ] (TODO) Add tests for service selection/configuration paths
- [ ] (TODO) Add integration checks for frontend-served app + API behavior (where practical)
- [ ] (TODO) Run and document all test results for the epic
