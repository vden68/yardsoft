import os

import pytest
from fastapi.testclient import TestClient

# Settings are read when the app is imported, so the environment must be ready before that.
os.environ.setdefault("SECRET_KEY", "test")
os.environ.setdefault("DATABASE_URL", "postgresql+asyncpg://test:test@localhost:5432/test")
os.environ.setdefault("OIDC_ISSUER", "http://auth.localhost/realms/yardsoft")
os.environ.setdefault("OIDC_CLIENT_SECRET", "test")


@pytest.fixture
def client():
    from office.main import app

    with TestClient(app, follow_redirects=False) as client:
        yield client
