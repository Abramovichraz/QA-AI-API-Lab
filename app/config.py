"""Application configuration loaded from environment variables."""

from dataclasses import dataclass
from functools import lru_cache
import os

from dotenv import load_dotenv


load_dotenv()

DEFAULT_GEMINI_MODEL = "gemini-2.0-flash-lite"
DEFAULT_GEMINI_TIMEOUT_SECONDS = 5.0
APP_VERSION = "1.1.0"


@dataclass(frozen=True)
class Settings:
    """Runtime settings for the API."""

    gemini_api_key: str | None
    gemini_model: str = DEFAULT_GEMINI_MODEL
    gemini_timeout_seconds: float = DEFAULT_GEMINI_TIMEOUT_SECONDS
    version: str = APP_VERSION

    @property
    def gemini_enabled(self) -> bool:
        return bool(self.gemini_api_key)


@lru_cache
def get_settings() -> Settings:
    """Return cached settings loaded from the current environment."""

    raw_api_key = os.getenv("GEMINI_API_KEY")
    api_key = raw_api_key.strip() if raw_api_key else None
    model = os.getenv("GEMINI_MODEL", DEFAULT_GEMINI_MODEL)
    timeout = float(
        os.getenv("GEMINI_TIMEOUT_SECONDS", str(DEFAULT_GEMINI_TIMEOUT_SECONDS))
    )
    return Settings(
        gemini_api_key=api_key,
        gemini_model=model,
        gemini_timeout_seconds=timeout,
    )


def reset_settings_cache() -> None:
    """Clear cached settings, mainly for tests that modify environment variables."""

    get_settings.cache_clear()
