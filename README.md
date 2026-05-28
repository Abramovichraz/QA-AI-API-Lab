# QA AI API Lab

## Overview

This is a portfolio QA automation project for testing an AI-backed API in a safe,
repeatable way. It uses FastAPI for the service, optional Google Gemini
integration for AI answers, and deterministic fallbacks so automated tests and CI
do not depend on a live AI provider.

The project demonstrates practical QA skills around API validation, AI response
handling, fallback behavior, negative testing, data-driven testing, OpenAPI
contract checks, CI/CD, and HTML reporting.

## Why This Project Matters

Modern QA engineers increasingly test products that depend on LLMs, external AI
providers, and uncertain response quality. This project shows how to validate
that kind of system without making the test suite flaky, expensive, or dependent
on secrets.

## Tech Stack

- Python
- FastAPI
- Pydantic
- Pytest
- Pytest HTML
- FastAPI TestClient
- Google Gemini SDK
- GitHub Actions
- Docker
- python-dotenv

## Project Structure

```text
qa-ai-api-lab/
|-- app/
|   |-- __init__.py
|   |-- api_server.py
|   |-- config.py
|   `-- services/
|       |-- __init__.py
|       `-- answer_service.py
|-- data/
|   `-- test_questions.json
|-- tests/
|   |-- conftest.py
|   |-- test_ai_fallback.py
|   |-- test_answer_api.py
|   |-- test_data_driven.py
|   |-- test_health.py
|   |-- test_openapi_contract.py
|   `-- test_validation.py
|-- reports/
|   `-- .gitkeep
|-- .github/
|   `-- workflows/
|       `-- tests.yml
|-- .dockerignore
|-- .env.example
|-- .gitignore
|-- Dockerfile
|-- LINKEDIN_POST.md
|-- ask_question.py
|-- list_models.py
|-- pytest.ini
|-- README.md
`-- requirements.txt
```

## API Endpoints

### `GET /`

Health check endpoint.

```json
{
  "status": "ok",
  "version": "1.1.0",
  "gemini_enabled": false
}
```

### `GET /api/v1/status`

Runtime status for demos and monitoring without exposing secrets.

```json
{
  "status": "ok",
  "version": "1.1.0",
  "gemini_enabled": false,
  "gemini_model": "gemini-2.0-flash-lite",
  "valid_sources": ["ai", "mock", "mock_generated"],
  "supported_question_count": 5
}
```

### `GET /api/v1/questions`

Returns deterministic questions covered by the local fallback knowledge base.

### `POST /api/v1/answer`

Request:

```json
{
  "question": "What is API testing?"
}
```

Response:

```json
{
  "answer": "API testing validates that application programming interfaces return...",
  "source": "mock",
  "elapsed_ms": 0.12
}
```

The `source` value is always one of:

- `ai`
- `mock`
- `mock_generated`

## Fallback Logic

The answer service follows this order:

1. If `GEMINI_API_KEY` exists, try Gemini using `GEMINI_MODEL`.
2. If Gemini returns a valid response, return `source: "ai"`.
3. If Gemini fails or no key exists, check the local knowledge base.
4. If the question is known, return `source: "mock"`.
5. If the question is unknown, return a safe generic fallback with
   `source: "mock_generated"`.

Gemini calls use a bounded timeout so a slow provider can fall back safely. No
real API key is required to run tests or CI.

## Test Strategy

The test suite covers:

- Health and runtime status checks
- Positive API testing
- Response schema validation
- OpenAPI contract validation
- Source value validation
- Response timing field validation
- Data-driven testing from JSON
- AI fallback behavior when Gemini is unavailable
- Negative testing for missing, empty, whitespace-only, oversized, and invalid
  request bodies

## Run Locally

Create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
python -m pip install -r requirements.txt
```

Start the API:

```bash
uvicorn app.api_server:app --reload
```

Open the interactive docs:

```text
http://127.0.0.1:8000/docs
```

Use the CLI client:

```bash
python ask_question.py
```

## Run Tests

```bash
python -m pytest
```

The tests use FastAPI `TestClient`, so the API server does not need to be
running.

The HTML report is generated automatically at:

```text
reports/report.html
```

## Run With Docker

Build the image:

```bash
docker build -t qa-ai-api-lab .
```

Run the API:

```bash
docker run --rm -p 8000:8000 qa-ai-api-lab
```

## CI/CD

The workflow in `.github/workflows/tests.yml` runs on every push and pull
request. It:

- Uses Python 3.11
- Installs project dependencies
- Runs `pytest`
- Uploads `reports/report.html` as a workflow artifact

The workflow does not require `GEMINI_API_KEY`.

## Environment Variables

Create a local `.env` file from `.env.example` if you want Gemini support:

```env
GEMINI_API_KEY=
GEMINI_MODEL=gemini-2.0-flash-lite
GEMINI_TIMEOUT_SECONDS=5
```

Never commit a real API key. `.env` is ignored by git.

## Suggested LinkedIn Screenshots

- FastAPI Swagger UI at `http://127.0.0.1:8000/docs`
- Successful `python -m pytest` run
- Generated `reports/report.html`
- GitHub Actions workflow passing
- Example response from `/api/v1/answer`
- Runtime status response from `/api/v1/status`

## Future Improvements

- Add coverage reporting
- Add response time threshold assertions for non-AI fallback paths
- Add Allure reporting as an alternative to pytest-html
- Add JSON Schema contract files for external consumers
- Add richer AI quality checks for hallucination-sensitive answers
