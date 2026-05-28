def test_missing_question_returns_422(client):
    response = client.post("/api/v1/answer", json={})

    assert response.status_code == 422


def test_empty_question_returns_400(client):
    response = client.post("/api/v1/answer", json={"question": ""})

    assert response.status_code == 400
    assert response.json()["detail"] == "Question cannot be empty."


def test_whitespace_only_question_returns_400(client):
    response = client.post("/api/v1/answer", json={"question": "   "})

    assert response.status_code == 400
    assert response.json()["detail"] == "Question cannot be empty."


def test_question_longer_than_limit_returns_422(client):
    response = client.post("/api/v1/answer", json={"question": "a" * 501})

    assert response.status_code == 422


def test_invalid_json_body_returns_error_response(client):
    response = client.post(
        "/api/v1/answer",
        content="{invalid json",
        headers={"Content-Type": "application/json"},
    )

    assert response.status_code == 422
    assert "detail" in response.json()
