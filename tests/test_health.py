
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.exc import SQLAlchemyError

from app.main import app
from app.core.config import get_settings


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def create_mock_engine(error=None):
    mock_connection = MagicMock()

    if error:
        mock_connection.execute = AsyncMock(side_effect=error)
    else:
        mock_connection.execute = AsyncMock(return_value=None)

    mock_context = MagicMock()
    mock_context.__aenter__ = AsyncMock(return_value=mock_connection)
    mock_context.__aexit__ = AsyncMock(return_value=None)

    mock_engine = MagicMock()
    mock_engine.connect.return_value = mock_context

    return mock_engine, mock_connection


def test_health_endpoint_returns_200(client):
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "app": get_settings().APP_NAME,
    }


def test_readiness_endpoint_returns_200_when_database_is_available(client):
    mock_engine, mock_connection = create_mock_engine()

    with patch("app.main.engine", mock_engine):
        response = client.get("/api/health/ready")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ready",
        "app": get_settings().APP_NAME,
        "database": "connected",
    }

    mock_connection.execute.assert_awaited_once()


def test_readiness_endpoint_returns_503_when_database_is_unavailable(client):
    mock_engine, mock_connection = create_mock_engine(
        error=SQLAlchemyError("Database unavailable")
    )

    with patch("app.main.engine", mock_engine):
        response = client.get("/api/health/ready")

    assert response.status_code == 503
    assert response.json() == {
        "detail": {
            "status": "not_ready",
            "database": "unavailable",
        }
    }

    mock_connection.execute.assert_awaited_once()
