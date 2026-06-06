# AGENTS.md

## Project Overview
Build a simple fullstack web application that accepts user-entered sentences and predicts sentiment as one of:
- Positive
- Negative
- Neutral

### Tech Stack
- **Backend:** Python + FastAPI
- **ML/NLP:** Hugging Face Transformers + PyTorch
- **Frontend:** HTML, CSS, JavaScript

---

## Engineering Standards

### Python Standards
- Use Python type hints for all functions, methods, and class attributes where applicable.
- Follow best practices for code organization, readability, and maintainability.
- Prefer small, testable functions and clear module boundaries.
- Use consistent formatting and linting conventions.
- Handle errors explicitly and return meaningful API responses.

### API Standards
- Define request/response models with Pydantic.
- Validate all user inputs.
- Keep endpoint contracts stable and documented.

### Frontend Standards
- Keep HTML semantic and accessible.
- Keep CSS modular and readable.
- Use clear, minimal JavaScript for API interaction and UI state.
- Show loading, success, and error states in the UI.

---

## Agile Delivery Process

Work must be planned and executed using epics, user stories, and tasks.

### Epic Structure
- Store epics in the `epics/` folder.
- Each epic file must be named:
  - `EPIC-<NUMBER>-<DESCRIPTION>.md`
- Each epic contains one or more user stories.

### Todo Tracking
- Keep a `todo.md` file in the project root.
- Every time an epic is created, copy all user stories and related tasks into `todo.md` as checklist items.
- **Do not remove prior epics/stories/tasks** from `todo.md`; preserve historical progress.

### Story Execution Rules
- Work on **ONE and only ONE** user story at a time.
- When a user story starts:
  - If inside a git repository, create a feature branch for that story.
  - Suggested branch format: `feature/epic-<n>-story-<n>-<short-description>`
- While implementing:
  - Update `todo.md` task states continuously (e.g., TODO, IN PROGRESS, DONE).

### Definition of Done (User Story)
A user story is complete only when:
- All tasks for that story are completed.
- All relevant tests pass.
- Implementation matches acceptance criteria.

After implementation appears complete:
1. Confirm completion with the user.
2. On user confirmation, merge the feature branch back into `main`.

### Definition of Done (Epic)
An epic is complete when all of its user stories are complete.

When an epic is completed:
- Inform the user explicitly.
- Suggest the next epic/plan to build.

---

## Recommended Initial Project Layout

```text
.
├── AGENTS.md
├── todo.md
├── epics/
│   └── EPIC-001-<description>.md
├── app/
│   ├── main.py
│   ├── api/
│   ├── services/
│   └── models/
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── app.js
└── tests/
```

This layout is a recommendation and can evolve by epic.
