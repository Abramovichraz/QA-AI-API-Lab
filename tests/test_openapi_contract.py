def test_openapi_contract_documents_public_endpoints(client):
    response = client.get("/openapi.json")

    assert response.status_code == 200
    paths = response.json()["paths"]

    assert "/" in paths
    assert "/api/v1/status" in paths
    assert "/api/v1/questions" in paths
    assert "/api/v1/answer" in paths


def test_answer_contract_documents_timing_field(client):
    response = client.get("/openapi.json")

    answer_schema = response.json()["components"]["schemas"]["AnswerResponse"]

    assert "elapsed_ms" in answer_schema["properties"]
    assert "elapsed_ms" in answer_schema["required"]
