# LEARNING.md

## Project Completion Summary

This project delivered a fullstack **sentiment analysis web app** using:
- **Backend:** FastAPI (Python)
- **ML/NLP:** Hugging Face Transformers + PyTorch
- **Frontend:** HTML, CSS, JavaScript
- **Testing:** Pytest + FastAPI TestClient

### What was built

#### Epic 1: Project scaffolding
- Created a clean project structure (`app/`, `frontend/`, `tests/`, `epics/`)
- Set up Python environment and dependencies with `uv`
- Built initial FastAPI app with `/health` endpoint

#### Epic 2: Frontend foundation + backend serving
- Added semantic HTML form for sentence input and submit
- Added colorful sentiment-themed CSS and responsive UI
- Served frontend through FastAPI (`/` and `/static/...`)

#### Epic 3: Sentiment inference + API wiring + UI results
- Introduced service abstraction with `SentimentService` protocol
- Implemented `NeutralSentimentService` baseline
- Added typed sentiment API: `POST /api/sentiment`
- Implemented `HuggingFaceSentimentService`
- Added env-based service selection (default now Hugging Face)
- Wired frontend submit to backend API via `fetch`
- Rendered sentiment result + confidence + emoji in UI
- Added integration tests across service config, API, and frontend serving

---

## Core Programming Concepts Used

## 1) Separation of concerns
The code separates responsibilities:
- `app/models/`: data contracts and types
- `app/services/`: business logic / sentiment inference implementations
- `app/main.py`: application wiring, routes, dependency injection
- `frontend/`: user interface and browser behavior

**Why this matters:** easier maintenance, testing, and swapping implementations.

## 2) Interface/Protocol-driven design
A `SentimentService` protocol defines what a sentiment service must do:
- `predict(sentence: str) -> SentimentResult`

Implementations (`NeutralSentimentService`, `HuggingFaceSentimentService`) follow the same contract.

**Why this decision:** API code doesn’t care *how* prediction happens; it only calls the contract.

## 3) Dependency injection
FastAPI dependency injection (`Depends(get_sentiment_service)`) is used for route logic.

**Why this decision:**
- decouples endpoint from concrete service class
- makes tests easy with dependency overrides
- supports runtime provider selection

## 4) Strong request/response contracts
Pydantic models validate and document API payloads:
- `SentimentRequest`
- `SentimentResponse`

**Why this decision:** catches bad input early and keeps API behavior consistent.

## 5) Graceful error handling
Handled scenarios include:
- empty input (validation or explicit `ValueError`)
- unsupported provider config
- model init/inference failures
- frontend network errors

**Why this decision:** real systems fail; predictable errors improve reliability.

## 6) Progressive delivery
Started with a neutral stub service before real ML.

**Why this decision:** let frontend/API progress early without blocking on model complexity.

## 7) Automated testing strategy
Used layered tests:
- unit tests for services and contracts
- API tests for route behavior
- integration tests for full flow and static/frontend checks

**Why this decision:** confidence and safe refactoring.

---

## Important Architectural Decisions (and rationale)

1. **Service abstraction first**
   - prevented route logic from being tied directly to Hugging Face
   - enabled baseline and real model implementations with same API

2. **Neutral baseline implementation before ML**
   - enabled API and frontend integration without waiting for model details
   - reduced complexity during early iterations

3. **Backend serves frontend assets**
   - single app process for local development
   - simpler deployment story for a beginner project

4. **Hugging Face as default provider**
   - app now performs real prediction by default
   - still supports fallback/controlled behavior via env vars

5. **Result UI with emoji + confidence**
   - faster user comprehension
   - confidence introduces model uncertainty concept early

---

## How a novice can build this app without AI

Follow this sequence manually:

## Step 1: Scaffold the project
Create folders/files:
- `app/main.py`
- `app/models/`, `app/services/`
- `frontend/index.html`, `frontend/styles.css`, `frontend/app.js`
- `tests/`

Install dependencies:
```bash
uv add fastapi uvicorn transformers torch
uv add --dev pytest
```

## Step 2: Create a minimal backend
In `app/main.py`:
- initialize `FastAPI()`
- add `GET /health` returning `{ "status": "ok" }`

Test with browser or curl.

## Step 3: Serve frontend from FastAPI
- mount static files: `/static`
- add route `/` returning `frontend/index.html`
- update HTML to load `/static/styles.css` and `/static/app.js`

## Step 4: Build the frontend form
In HTML:
- textarea + submit button
- status elements for loading/success/error

In JS:
- prevent default form submit
- validate non-empty sentence
- manage status display

## Step 5: Define data models and service contract
Create:
- `SentimentLabel` enum (`positive`, `neutral`, `negative`)
- `SentimentResult`
- `SentimentService` protocol with `predict()`

## Step 6: Add baseline service
Implement `NeutralSentimentService` returning neutral for valid input.

## Step 7: Add sentiment API
Create request/response models and add:
- `POST /api/sentiment`
- route validates input and calls service

## Step 8: Connect frontend to API
In `frontend/app.js`:
- `fetch('/api/sentiment', { method: 'POST', ... })`
- handle success and error responses

## Step 9: Add Hugging Face service
Implement `HuggingFaceSentimentService`:
- load pipeline
- run inference
- map model labels to app labels
- add confidence/neutral threshold logic

## Step 10: Add provider configuration
Use environment variables:
- `SENTIMENT_SERVICE_PROVIDER` (`huggingface` or `neutral`)
- `HF_SENTIMENT_MODEL`
- `HF_NEUTRAL_THRESHOLD`

## Step 11: Show results in UI
Display:
- label
- confidence
- emoji mapping (🙂 😐 🙁)

## Step 12: Write tests continuously
At minimum:
- health endpoint test
- service tests
- API validation tests
- integration flow tests

Run often:
```bash
uv run pytest -q
```

---

## Practical advice for beginners

- Build in tiny increments; run tests after each change.
- Keep functions small and explicit.
- Use type hints everywhere in Python.
- Validate input at the API boundary.
- Prefer interfaces/protocols for components that may change.
- Start with deterministic logic (stubs), then add ML complexity.
- When stuck, reproduce with the smallest failing test first.

---

## Final takeaway

This project is a good example of **engineering a feature-complete app step by step**:
- start simple,
- define contracts,
- wire components safely,
- then add ML sophistication,
- and protect it all with tests.

That process is more important than any specific framework—and it’s exactly how you can build robust apps on your own.