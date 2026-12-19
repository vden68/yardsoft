import os

import pytest
from fastapi.testclient import TestClient

# Settings are read when the app is imported, so the environment must be ready before that.
os.environ.setdefault("DATABASE_URL", "postgresql+asyncpg://test:test@localhost:5432/test")
os.environ.setdefault("PUBLIC_URL", "http://portal.localhost")
os.environ.setdefault("HOME_URL", "http://home.localhost")


@pytest.fixture
def client():
    from portal.main import app

    with TestClient(app, follow_redirects=False) as client:
        yield client
