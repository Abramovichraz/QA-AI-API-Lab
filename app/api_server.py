"""FastAPI application for QA AI API Lab."""

from time import perf_counter
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.config import APP_VERSION, get_settings
from app.services.answer_service import (
    VALID_SOURCES,
    get_answer,
    get_supported_questions,
)


app = FastAPI(
    title="QA AI API Lab",
    description=(
        "A portfolio QA automation API that validates AI-backed answers, "
        "deterministic fallbacks, negative cases, and response contracts."
    ),
    version=APP_VERSION,
)


class QuestionRequest(BaseModel):
    question: str = Field(
        ...,
        max_length=500,
        examples=["What is API testing?"],
    )


class AnswerResponse(BaseModel):
    answer: str
    source: Literal["ai", "mock", "mock_generated"]
    elapsed_ms: float = Field(..., ge=0)


class HealthResponse(BaseModel):
    status: Literal["ok"]
    version: str
    gemini_enabled: bool


class StatusResponse(HealthResponse):
    gemini_model: str
    valid_sources: list[str]
    supported_question_count: int


class SupportedQuestionsResponse(BaseModel):
    questions: list[str]
    count: int


@app.get("/", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """Return API health and Gemini configuration status."""

    settings = get_settings()
    return HealthResponse(
        status="ok",
        version=settings.version,
        gemini_enabled=settings.gemini_enabled,
    )


@app.get("/api/v1/status", response_model=StatusResponse)
async def api_status() -> StatusResponse:
    """Return demo-friendly runtime status without exposing secrets."""

    settings = get_settings()
    return StatusResponse(
        status="ok",
        version=settings.version,
        gemini_enabled=settings.gemini_enabled,
        gemini_model=settings.gemini_model,
        valid_sources=sorted(VALID_SOURCES),
        supported_question_count=len(get_supported_questions()),
    )


@app.get("/api/v1/questions", response_model=SupportedQuestionsResponse)
async def supported_questions() -> SupportedQuestionsResponse:
    """Return deterministic questions that are covered by local fallback data."""

    questions = get_supported_questions()
    return SupportedQuestionsResponse(questions=questions, count=len(questions))


@app.post("/api/v1/answer", response_model=AnswerResponse)
async def answer_question(request: QuestionRequest) -> AnswerResponse:
    """Answer a user question using Gemini when available or safe fallbacks."""

    if not request.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    start_time = perf_counter()
    result = get_answer(request.question)
    elapsed_ms = round((perf_counter() - start_time) * 1000, 2)

    if result["source"] not in VALID_SOURCES:
        raise HTTPException(status_code=500, detail="Invalid answer source.")

    return AnswerResponse(
        answer=result["answer"],
        source=result["source"],
        elapsed_ms=elapsed_ms,
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.api_server:app", host="0.0.0.0", port=8000, reload=True)
