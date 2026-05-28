def test_health_check_returns_ok(client):
    response = client.get("/")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["version"] == "1.1.0"
    assert "gemini_enabled" in body
    assert isinstance(body["gemini_enabled"], bool)


def test_blank_gemini_api_key_is_disabled(client, monkeypatch):
    from app.config import reset_settings_cache

    monkeypatch.setenv("GEMINI_API_KEY", "   ")
    reset_settings_cache()

    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["gemini_enabled"] is False


def test_status_endpoint_exposes_runtime_contract(client):
    response = client.get("/api/v1/status")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["version"] == "1.1.0"
    assert body["gemini_enabled"] is False
    assert body["gemini_model"]
    assert set(body["valid_sources"]) == {"ai", "mock", "mock_generated"}
    assert body["supported_question_count"] >= 5


def test_supported_questions_endpoint_returns_demo_questions(client):
    response = client.get("/api/v1/questions")

    assert response.status_code == 200
    body = response.json()
    assert body["count"] == len(body["questions"])
    assert "what is api testing?" in body["questions"]
