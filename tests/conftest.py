"""Shared pytest fixtures for deterministic API tests."""

import pytest
from fastapi.testclient import TestClient

from app.api_server import app
from app.config import reset_settings_cache


@pytest.fixture(autouse=True)
def disable_gemini_by_default(monkeypatch):
    """Keep tests deterministic and CI-safe unless a test opts in explicitly."""

    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    reset_settings_cache()
    yield
    reset_settings_cache()


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)
