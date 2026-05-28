# LinkedIn Post Draft

I built a QA automation portfolio project for testing an AI-backed API.

The idea was simple: many modern products depend on LLMs or external AI
providers, but automated tests should still be reliable when the provider is
slow, unavailable, or not configured in CI.

So I created a FastAPI question-answering API with optional Google Gemini
support and deterministic fallback behavior. Then I tested it like a real QA
project:

- Positive API tests
- Negative validation tests
- Data-driven test cases from JSON
- AI fallback tests
- OpenAPI contract checks
- Response schema validation
- Runtime status endpoint
- HTML test report generation
- GitHub Actions CI
- Docker support

The test suite runs without requiring a real API key, which keeps CI stable and
repeatable while still proving the application handles AI provider behavior
safely.

For me, the most important lesson was this:

Testing AI features is not only about checking the answer. It is also about
checking contracts, fallback paths, source transparency, invalid input,
observability, and repeatability.

Tech stack:
Python, FastAPI, Pytest, Pydantic, pytest-html, GitHub Actions, Docker, Gemini
SDK.

GitHub: [add your repository link here]

#QA #AutomationTesting #APITesting #Python #FastAPI #Pytest #AI #SoftwareTesting

## Screenshot Checklist

Use 3 to 5 screenshots:

1. Swagger UI showing the `/api/v1/answer`, `/api/v1/status`, and
   `/api/v1/questions` endpoints.
2. Terminal output showing `23 passed`.
3. The generated `reports/report.html`.
4. GitHub Actions passing.
5. Example answer response showing `source` and `elapsed_ms`.
