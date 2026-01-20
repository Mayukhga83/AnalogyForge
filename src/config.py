"""Application configuration and model policy."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env")


@dataclass(frozen=True)
class Settings:
    openai_api_key: str | None
    default_test_model: str
    agent_model: str
    evaluation_model: str
    embedding_model: str
    prompt_version: str = "1.0.0"
    scoring_version: str = "1.0.0"


LOW_COST_MODELS: dict[str, str] = {
    "GPT-5.4 mini — recommended": "gpt-5.4-mini",
    "GPT-5.4 nano — cheapest": "gpt-5.4-nano",
}


def _streamlit_secret(name: str) -> str | None:
    """Read a Streamlit secret without making Streamlit a CLI dependency."""
    try:
        import streamlit as st

        return st.secrets.get(name)
    except Exception:
        return None


def _setting(name: str, default: str | None = None) -> str | None:
    """Read configuration from environment variables or Streamlit secrets."""
    return os.getenv(name) or _streamlit_secret(name) or default


def get_settings(require_api_key: bool = False) -> Settings:
    settings = Settings(
        openai_api_key=_setting("OPENAI_API_KEY"),
        default_test_model=_setting("ANALOGYFORGE_TEST_MODEL", "gpt-5.4-mini") or "gpt-5.4-mini",
        agent_model=_setting("ANALOGYFORGE_AGENT_MODEL", "gpt-5.4") or "gpt-5.4",
        evaluation_model=_setting("ANALOGYFORGE_EVAL_MODEL", "gpt-5.4") or "gpt-5.4",
        embedding_model=_setting("ANALOGYFORGE_EMBEDDING_MODEL", "text-embedding-3-small") or "text-embedding-3-small",
    )
    if require_api_key and not settings.openai_api_key:
        raise RuntimeError(
            "OPENAI_API_KEY is missing. Add it to .env locally or to Streamlit Cloud secrets."
        )
    return settings
