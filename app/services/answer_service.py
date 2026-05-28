"""Answer generation service with optional Gemini integration and safe fallback."""

import logging
from typing import Dict, TypedDict

from app.config import get_settings


VALID_SOURCES = {"ai", "mock", "mock_generated"}
logger = logging.getLogger(__name__)


class AnswerResult(TypedDict):
    answer: str
    source: str


KNOWLEDGE_BASE: Dict[str, str] = {
    "what is ai": (
        "Artificial intelligence is the field of building computer systems that "
        "can perform tasks that usually require human intelligence, such as "
        "reasoning, language understanding, pattern recognition, and decision "
        "support."
    ),
    "what is machine learning": (
        "Machine learning is a branch of artificial intelligence where models "
        "learn patterns from data and use those patterns to make predictions, "
        "classifications, or decisions without being explicitly programmed for "
        "every scenario."
    ),
    "what is api testing": (
        "API testing validates that application programming interfaces return "
        "the correct status codes, response schemas, data values, error messages, "
        "and business behavior across positive, negative, and edge-case requests."
    ),
    "what is test automation": (
        "Test automation uses code and tools to run repeatable checks against "
        "software features. It helps teams catch regressions quickly, validate "
        "critical workflows, and improve confidence in releases."
    ),
    "what is ci/cd": (
        "CI/CD stands for continuous integration and continuous delivery or "
        "deployment. It automates building, testing, and releasing software so "
        "teams can ship changes more safely and more frequently."
    ),
}


def _normalize_question(question: str) -> str:
    normalized = question.lower().strip().rstrip("?.!").strip()
    return " ".join(normalized.split())


def _get_gemini_answer(question: str) -> str:
    import google.generativeai as genai

    settings = get_settings()
    genai.configure(api_key=settings.gemini_api_key)
    model = genai.GenerativeModel(settings.gemini_model)
    response = model.generate_content(
        question,
        request_options={"timeout": settings.gemini_timeout_seconds},
    )
    answer = getattr(response, "text", "")
    return answer.strip()


def get_supported_questions() -> list[str]:
    """Return the built-in questions covered by deterministic mock answers."""

    return [f"{question}?" for question in KNOWLEDGE_BASE]


def get_answer(question: str) -> AnswerResult:
    """Return an answer and source for a question."""

    settings = get_settings()

    if settings.gemini_enabled:
        try:
            answer = _get_gemini_answer(question)
            if answer:
                return {"answer": answer, "source": "ai"}
        except Exception:
            # Gemini is optional. Any provider error should fall back safely.
            logger.warning(
                "Gemini answer generation failed; using fallback.",
                exc_info=True,
            )

    normalized_question = _normalize_question(question)
    if normalized_question in KNOWLEDGE_BASE:
        return {"answer": KNOWLEDGE_BASE[normalized_question], "source": "mock"}

    return {
        "answer": (
            f"I do not have a predefined answer for '{question}', but this is "
            "a useful testing topic to explore through API validation, response "
            "quality checks, context analysis, and reliable fallback behavior."
        ),
        "source": "mock_generated",
    }
