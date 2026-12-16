import os

os.environ.setdefault("SECRET_KEY", "test-secret-key-at-least-32-bytes-long")
os.environ["FINNHUB_API_KEY"] = ""
os.environ["MARKET_DATA_API_KEY"] = ""
os.environ["NEWSAPI_KEY"] = ""
os.environ["FRONTEND_URL"] = "http://localhost:3000"

import pytest


@pytest.fixture(autouse=True)
def _reset_rate_limiter():
    from backend.limiter import limiter

    limiter.reset()
    yield
    limiter.reset()
