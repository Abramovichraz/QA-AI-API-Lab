from app.config import reset_settings_cache


def test_app_works_when_gemini_api_key_is_missing(client):
    response = client.post("/api/v1/answer", json={"question": "What is AI?"})

    assert response.status_code == 200
    assert response.json()["source"] == "mock"


def test_app_falls_back_when_gemini_is_unavailable(client, monkeypatch):
    def raise_provider_error(question):
        raise RuntimeError("Gemini unavailable")

    monkeypatch.setenv("GEMINI_API_KEY", "fake-test-key")
    reset_settings_cache()
    monkeypatch.setattr(
        "app.services.answer_service._get_gemini_answer",
        raise_provider_error,
    )

    response = client.post("/api/v1/answer", json={"question": "What is CI/CD?"})

    assert response.status_code == 200
    assert response.json()["source"] == "mock"


def test_unknown_question_returns_mock_generated_when_gemini_disabled(client):
    response = client.post(
        "/api/v1/answer",
        json={"question": "How does exploratory testing help teams?"},
    )

    assert response.status_code == 200
    assert response.json()["source"] == "mock_generated"
