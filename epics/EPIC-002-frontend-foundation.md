# EPIC-002: Frontend Foundation and Backend Serving

## Epic Goal
Build the first functional frontend experience for the sentiment app, including a semantic HTML input flow, vibrant sentiment-themed styling, and FastAPI integration to serve the frontend from the backend.

## Scope
1. Create a basic HTML UI with sentence input and submit button.
2. Apply a colorful, sentiment-forward visual theme with CSS.
3. Serve frontend assets/pages from the FastAPI backend.

## User Stories

### US-003: As a user, I want a simple sentence input form so that I can submit text for sentiment analysis.
**Acceptance Criteria**
- `frontend/index.html` contains a semantic form structure.
- UI includes:
  - A labeled text input (or textarea) for entering a sentence.
  - A submit button to trigger form submission.
- JavaScript submission handler is wired and currently performs a no-op backend call placeholder (or stubbed behavior) without sentiment prediction.
- Basic loading/success/error placeholders exist in the DOM for future API integration.

**Tasks**
- Add semantic markup in `frontend/index.html` for sentence capture and submit action.
- Add accessible labels, helper text, and ARIA-friendly status regions.
- Implement no-op submit handling in `frontend/app.js` (prevent default, placeholder action, status updates).
- Ensure structure is ready for backend sentiment endpoint integration.

---

### US-004: As a user, I want an expressive and colorful interface so that the app visually communicates the sentiment concept.
**Acceptance Criteria**
- `frontend/styles.css` applies a clear, colorful sentiment-forward theme.
- Styling supports readability/accessibility (contrast, spacing, responsive layout).
- Submit, input, and state/feedback areas are visually distinct.
- Theme includes positive/negative/neutral visual cues (e.g., accent colors/icons/sections) without changing backend behavior.

**Tasks**
- Define color tokens/palette for sentiment-inspired theme.
- Style layout container, typography, input controls, and submit button.
- Style loading/success/error status blocks.
- Add responsive rules for desktop and mobile-friendly rendering.

---

### US-005: As a developer, I want FastAPI to serve the frontend so that the app can be run as a single fullstack service.
**Acceptance Criteria**
- FastAPI serves the frontend entry page from backend routes.
- Static assets (CSS/JS) are correctly delivered by FastAPI.
- Visiting the app root renders the frontend page successfully.
- Existing `/health` endpoint remains functional.

**Tasks**
- Update `app/main.py` to mount/static serve the `frontend/` directory.
- Add route for `/` that returns the frontend page.
- Verify `frontend/styles.css` and `frontend/app.js` are accessible when served via backend.
- Validate `/` and `/health` behavior via local run/tests.

## Definition of Done
- All three user stories are fully completed.
- All related tasks are marked done in `todo.md`.
- Relevant backend/frontend checks pass.
- User confirms each story completion before merge.