from app.services.answer_service import VALID_SOURCES


def test_valid_question_returns_200(client):
    response = client.post("/api/v1/answer", json={"question": "What is API testing?"})

    assert response.status_code == 200


def test_answer_response_schema_is_correct(client):
    response = client.post("/api/v1/answer", json={"question": "What is test automation?"})

    body = response.json()
    assert set(body.keys()) == {"answer", "source", "elapsed_ms"}
    assert isinstance(body["answer"], str)
    assert isinstance(body["source"], str)
    assert isinstance(body["elapsed_ms"], float)
    assert body["answer"].strip()
    assert body["elapsed_ms"] >= 0


def test_source_value_is_valid(client):
    response = client.post("/api/v1/answer", json={"question": "What is AI?"})

    assert response.json()["source"] in VALID_SOURCES


def test_known_mock_question_returns_mock_without_gemini(client):
    response = client.post("/api/v1/answer", json={"question": "What is machine learning?"})

    assert response.status_code == 200
    assert response.json()["source"] == "mock"
