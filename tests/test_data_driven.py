import json
from pathlib import Path

import pytest


DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "test_questions.json"


def load_test_cases():
    with DATA_FILE.open(encoding="utf-8") as file:
        return json.load(file)


@pytest.mark.parametrize("test_case", load_test_cases())
def test_question_responses_are_valid(client, test_case):
    response = client.post("/api/v1/answer", json={"question": test_case["question"]})

    assert response.status_code == 200

    body = response.json()
    assert "answer" in body
    assert "source" in body

    answer = body["answer"]
    source = body["source"]

    assert isinstance(answer, str)
    assert answer.strip()
    assert len(answer) >= 20
    assert source in test_case["expected_sources"]

    if source != "ai":
        answer_lower = answer.lower()
        assert any(
            keyword.lower() in answer_lower
            for keyword in test_case["expected_keywords"]
        )
