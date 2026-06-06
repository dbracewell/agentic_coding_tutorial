# EPIC-003: Sentiment Inference, API Wiring, and UI Results

## Epic Goal
Deliver end-to-end sentiment prediction flow by introducing a sentiment service abstraction, implementing both a neutral stub and Hugging Face-backed predictor, exposing prediction endpoints, wiring frontend API calls, rendering sentiment results with emoji, and adding integration tests.

## Scope
1. Define a `SentimentService` interface/protocol.
2. Add a simple neutral-only implementation.
3. Add backend sentiment API endpoint(s) that use the service.
4. Implement `HuggingFaceSentimentService` for real model inference.
5. Connect frontend submission flow to backend sentiment endpoint(s).
6. Display sentiment result with sentiment-specific emoji in UI.
7. Add integration tests for backend and frontend flow.

## User Stories

### US-006: Sentiment service abstraction
**As a developer, I want a `SentimentService` interface/protocol so that sentiment implementations are swappable and testable.**

**Acceptance Criteria**
- A service contract is defined (e.g., Protocol/ABC) with typed input/output.
- Contract supports at least three labels: `positive`, `negative`, `neutral`.
- Shared response model/type is reusable by API and service implementations.

**Tasks**
- Define sentiment label/type model in `app/models/`.
- Define `SentimentService` protocol/interface in `app/services/`.
- Add docstrings and type hints for all contract methods.
- Add unit test(s) validating contract usage expectations.

---

### US-007: Neutral baseline implementation
**As a developer, I want a simple sentiment implementation that always returns neutral so that the API can be developed and tested before model integration.**

**Acceptance Criteria**
- `NeutralSentimentService` implements the `SentimentService` contract.
- Any non-empty input returns neutral sentiment payload.
- Invalid input behavior is explicit and consistent with API validation strategy.

**Tasks**
- Create `NeutralSentimentService` in `app/services/`.
- Implement deterministic neutral response.
- Add unit tests for normal and edge-case input behavior.

---

### US-008: Backend sentiment endpoint using service abstraction
**As a frontend client, I want an API endpoint that returns sentiment for a sentence so that the UI can request predictions.**

**Acceptance Criteria**
- A typed request/response model is defined with Pydantic.
- Endpoint validates input sentence and returns stable JSON contract.
- Endpoint delegates prediction to injected/configured `SentimentService`.
- `/health` remains unchanged and functional.

**Tasks**
- Add API request/response schemas in `app/models/` (or `app/api/` per module layout).
- Implement sentiment route (e.g., `POST /api/sentiment`).
- Wire service dependency in app startup/configuration.
- Add endpoint tests for success and validation errors.

---

### US-009: Hugging Face service implementation
**As a developer, I want a `HuggingFaceSentimentService` so that the app can produce real model-based sentiment predictions.**

**Acceptance Criteria**
- Service loads/configures a Hugging Face sentiment model.
- Service maps model output to app-level labels (`positive`, `negative`, `neutral`).
- Errors from model loading/inference are handled explicitly.
- Service can be selected/configured without breaking existing API contract.

**Tasks**
- Implement `HuggingFaceSentimentService` in `app/services/`.
- Add model label mapping strategy (including neutral handling policy).
- Add configuration option/env var for implementation selection.
- Add unit tests with mocks/fakes around model inference paths.

---

### US-010: Frontend request wiring to backend
**As a user, I want submit action to call the backend sentiment endpoint so that my sentence is analyzed.**

**Acceptance Criteria**
- Frontend submit handler sends request to backend endpoint.
- Request payload matches backend schema.
- Loading/success/error states are updated based on network response.
- Network or validation errors are shown clearly in UI.

**Tasks**
- Replace no-op submit logic in `frontend/app.js` with `fetch` call.
- Parse/handle JSON responses and error payloads.
- Keep accessibility status regions updated for each UI state.
- Add frontend tests (if test harness exists) or document manual verification steps.

---

### US-011: Frontend sentiment result rendering with emoji
**As a user, I want to see the predicted sentiment and emoji so that results are immediately understandable.**

**Acceptance Criteria**
- UI displays sentiment text result after successful prediction.
- Emoji mapping is implemented:
  - positive → 🙂 (or similar)
  - neutral → 😐
  - negative → 🙁 (or similar)
- Result area is accessible and visually distinct.
- Existing loading/error handling remains intact.

**Tasks**
- Add result container/markup in `frontend/index.html`.
- Add result rendering/mapping logic in `frontend/app.js`.
- Add CSS styles in `frontend/styles.css` for result states.
- Validate behavior for positive/neutral/negative and error scenarios.

---

### US-012: End-to-end and integration test coverage
**As a developer, I want integration tests across service, API, and UI behavior so that sentiment flow is reliable.**

**Acceptance Criteria**
- Integration tests cover successful sentiment prediction flow.
- Tests cover invalid input and backend error scenarios.
- Tests verify endpoint contract stability.
- Test suite runs successfully in local dev workflow.

**Tasks**
- Add backend integration tests for `/api/sentiment` request/response behavior.
- Add tests for service selection/configuration paths.
- Add integration checks for frontend-served app + API behavior (where practical).
- Run and document all test results for the epic.

## Definition of Done
- All user stories (US-006 through US-012) are completed.
- All tasks are marked done in `todo.md`.
- Backend/frontend tests and integration checks pass.
- User confirms completion of each story before merge.
- Epic completion is communicated explicitly with next-step recommendation.