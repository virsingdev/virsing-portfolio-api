
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from fastapi import HTTPException
from fastapi.security import HTTPAuthorizationCredentials
from fastapi.testclient import TestClient

from app.api.deps import get_current_active_superuser, get_current_user
from app.core.database import get_db
from app.core.security import decode_access_token
from app.main import app


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def mock_db():
    return AsyncMock()


@pytest.fixture
def mock_user():
    return SimpleNamespace(
        id=1,
        email="admin@example.com",
        hashed_password="hashed-password",
        is_active=True,
        is_superuser=True,
    )


def override_database(db):
    async def override_get_db():
        yield db

    app.dependency_overrides[get_db] = override_get_db


def clear_overrides():
    app.dependency_overrides.clear()


def test_login_returns_access_token(client, mock_db, mock_user):
    result = MagicMock()
    result.scalar_one_or_none.return_value = mock_user
    mock_db.execute.return_value = result

    override_database(mock_db)

    try:
        with patch("app.api.v1.endpoints.auth.verify_password", return_value=True):
            response = client.post(
                "/api/auth/login",
                json={
                    "email": "ADMIN@example.com",
                    "password": "correct-password",
                },
            )

        assert response.status_code == 200

        data = response.json()
        assert data["token_type"] == "bearer"
        assert data["access_token"]

        assert decode_access_token(data["access_token"]) == "1"
        mock_db.execute.assert_awaited_once()
    finally:
        clear_overrides()


def test_login_rejects_unknown_user(client, mock_db):
    result = MagicMock()
    result.scalar_one_or_none.return_value = None
    mock_db.execute.return_value = result

    override_database(mock_db)

    try:
        response = client.post(
            "/api/auth/login",
            json={
                "email": "unknown@example.com",
                "password": "wrong-password",
            },
        )

        assert response.status_code == 401
        assert response.json()["detail"] == "Incorrect email or password"
    finally:
        clear_overrides()


def test_login_rejects_incorrect_password(client, mock_db, mock_user):
    result = MagicMock()
    result.scalar_one_or_none.return_value = mock_user
    mock_db.execute.return_value = result

    override_database(mock_db)

    try:
        with patch("app.api.v1.endpoints.auth.verify_password", return_value=False):
            response = client.post(
                "/api/auth/login",
                json={
                    "email": mock_user.email,
                    "password": "wrong-password",
                },
            )

        assert response.status_code == 401
        assert response.json()["detail"] == "Incorrect email or password"
    finally:
        clear_overrides()


def test_login_rejects_inactive_user(client, mock_db, mock_user):
    mock_user.is_active = False

    result = MagicMock()
    result.scalar_one_or_none.return_value = mock_user
    mock_db.execute.return_value = result

    override_database(mock_db)

    try:
        with patch("app.api.v1.endpoints.auth.verify_password", return_value=True):
            response = client.post(
                "/api/auth/login",
                json={
                    "email": mock_user.email,
                    "password": "correct-password",
                },
            )

        assert response.status_code == 401
        assert response.json()["detail"] == "Incorrect email or password"
    finally:
        clear_overrides()


@pytest.mark.asyncio
async def test_get_current_user_returns_active_user(mock_db, mock_user):
    result = MagicMock()
    result.scalar_one_or_none.return_value = mock_user
    mock_db.execute.return_value = result

    credentials = HTTPAuthorizationCredentials(
        scheme="Bearer",
        credentials="valid-token",
    )

    with patch(
        "app.api.deps.decode_access_token",
        return_value="1",
    ):
        user = await get_current_user(
            credentials=credentials,
            db=mock_db,
        )

    assert user == mock_user
    mock_db.execute.assert_awaited_once()


@pytest.mark.asyncio
async def test_get_current_user_rejects_missing_credentials(mock_db):
    with pytest.raises(HTTPException) as exc_info:
        await get_current_user(
            credentials=None,
            db=mock_db,
        )

    assert exc_info.value.status_code == 401
    assert exc_info.value.detail == "Not authenticated"


@pytest.mark.asyncio
async def test_get_current_user_rejects_invalid_token(mock_db):
    credentials = HTTPAuthorizationCredentials(
        scheme="Bearer",
        credentials="invalid-token",
    )

    with patch(
        "app.api.deps.decode_access_token",
        return_value=None,
    ):
        with pytest.raises(HTTPException) as exc_info:
            await get_current_user(
                credentials=credentials,
                db=mock_db,
            )

    assert exc_info.value.status_code == 401
    assert exc_info.value.detail == "Invalid or expired token"


@pytest.mark.asyncio
async def test_get_current_user_rejects_non_numeric_subject(mock_db):
    credentials = HTTPAuthorizationCredentials(
        scheme="Bearer",
        credentials="valid-token",
    )

    with patch(
        "app.api.deps.decode_access_token",
        return_value="admin@example.com",
    ):
        with pytest.raises(HTTPException) as exc_info:
            await get_current_user(
                credentials=credentials,
                db=mock_db,
            )

    assert exc_info.value.status_code == 401
    assert exc_info.value.detail == "Invalid token subject"


@pytest.mark.asyncio
async def test_get_current_user_rejects_inactive_or_missing_user(mock_db):
    result = MagicMock()
    result.scalar_one_or_none.return_value = None
    mock_db.execute.return_value = result

    credentials = HTTPAuthorizationCredentials(
        scheme="Bearer",
        credentials="valid-token",
    )

    with patch(
        "app.api.deps.decode_access_token",
        return_value="1",
    ):
        with pytest.raises(HTTPException) as exc_info:
            await get_current_user(
                credentials=credentials,
                db=mock_db,
            )

    assert exc_info.value.status_code == 401
    assert exc_info.value.detail == "User not found or inactive"


@pytest.mark.asyncio
async def test_superuser_dependency_allows_superuser(mock_user):
    user = await get_current_active_superuser(current_user=mock_user)

    assert user == mock_user


@pytest.mark.asyncio
async def test_superuser_dependency_rejects_regular_user(mock_user):
    mock_user.is_superuser = False

    with pytest.raises(HTTPException) as exc_info:
        await get_current_active_superuser(current_user=mock_user)

    assert exc_info.value.status_code == 403
    assert exc_info.value.detail == "Not enough privileges"

