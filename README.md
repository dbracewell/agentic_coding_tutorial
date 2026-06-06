# Agentic AI Coding Tutorial

We will take a look at how to use the **Agile** methodology with agentic coding to build a simple fullstack sentiment app.

## Run the App

### 1) Install dependencies
```bash
uv sync
```

### 2) Start the FastAPI server
```bash
uv run uvicorn app.main:app --reload
```

The app will be available at:
- API base: `http://127.0.0.1:8000`
- Health check: `http://127.0.0.1:8000/health`

## Run Tests

```bash
uv run pytest -q
```

## Automated Integration Coverage (US-012)

Key integration scenarios are covered in:
- `tests/test_integration_sentiment_flow.py`
- `tests/test_service_configuration.py`

These include:
- successful sentiment API contract responses
- invalid input and backend failure paths
- frontend page/static asset serving checks
- service selection + lazy service initialization behavior

## Manual Verification (US-009 frontend wiring)

1. Start the app:
   ```bash
   uv run uvicorn app.main:app --reload
   ```
2. Open `http://127.0.0.1:8000` in the browser.
3. Enter a sentence and click **Analyze sentiment**.
4. Confirm you see a success status that includes:
   - `Detected sentiment: <label>.`
5. Confirm the **Result** section appears with sentiment text, confidence, and emoji:
   - positive → 🙂
   - neutral → 😐
   - negative → 🙁
6. Try submitting an empty value and confirm validation error text appears.
7. (Optional) Stop the backend and submit again to confirm network error handling.

## Prompts

### AGENTS.md

```
Create an AGENTS.md file for a web app that will take sentences from users and determine the sentiment (positive, negative, or neutral). The tech stack will Python using FastAPI, Huggingface + PyTorch, HTML, CSS & JS for front end. All python code should use type hints and best practices.  

We will use an agile methodology.  We will break down the project into epics which are stored in the epics folder. Each epic is named EPIC-<NUMBER>-<DESCRIPTION>.md  and is be made up of one or more user stories. Every time an epic is created the user stories and related tasks are copied as a checklist of items into todo.md in the project root (keep previous epics, stories and tasks in place so the user can see the progress). We should work on ONE and only ONE user story at a time. When a user story is started, create a git feature branch if in a git repository. As the user story is being worked on the tasks in todo.md should be updated and marked as in progress or completed. A user story is done, when all tasks are completed and all tests pass. After you think the story is complete confirm with the user and on confirmation merge the feature branch back into main.  An epic is done when all user stories are completed. After an epic is done inform the user and suggest the next plan (epic) to build.
```
### Epic 1

```
Create an epic for project scaffolding. We need to 1) build out the directory structure, 2) initialize uv with python 3.13, 3) Add the required libraries from AGENTS.md, 4)Create a basic FastAPI app with a health check endpoint
```

### Epic 2

```
Let's create an epic for building out the front end. We need to 1) Develop the basic HTML structure which include an input for the user to type a sentence and a button to submit the sentence to the backend (noop right now); 2) We need to style html using css with a colorful theme that screams "sentiment; 3) We need to serve the frontend from the backend
```

### Epic 3

```
Create the epic, but break it down into stories. 1) Implement a SentimentService interface/protocol; 2) Create a simple implementation that only returns neutral; 3) Create the backend api endpoints that use the service to return sentiment; 3) Create a HuggingFaceSentimentService that loads and predicts using a model; 4) Connect the frontend to the backend; 5) Update the frontend to display the result and add emoji for positive, negative, and neutral; and 6) Create integration tests
```

### Learning Prompt

```
Let's mark this project complete by writing a LEARNING.md where you summarize the work done, the programming concepts used, why decisions were made, and provide guidance on how a novice programemr could build this app by themselves without AI.
```

