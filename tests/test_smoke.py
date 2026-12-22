"""Smoke tests that gate deployment to the Hugging Face Space.

These run in CI with dummy API keys (see .github/workflows/sync-to-hf-space.yml).
They must never call OpenAI, Tavily, or Pinecone — they only prove the app
imports, configures, and serves its health endpoint. The chat endpoint is
deliberately not exercised here.
"""

from fastapi.testclient import TestClient

from app.core.config import get_settings
from app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json().get("status") == "ok"


def test_home_page_loads():
    response = client.get("/")
    assert response.status_code == 200


def test_model_defaults():
    settings = get_settings()
    assert settings.openai_model == "gpt-4o-mini"
    assert settings.embedding_model == "text-embedding-3-small"
    assert settings.pinecone_index_name == "fde-it-support-rag"
    assert settings.pinecone_namespace == "company-it-kb"
