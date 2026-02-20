"""
Tests for the authentication endpoints on dummyjson.com.

Covers login success, invalid credentials, missing fields,
and token validation to verify authentication flows.
"""

import pytest
from utils.test_data import (
    DUMMYJSON_VALID_USERNAME,
    DUMMYJSON_VALID_PASSWORD,
    DUMMYJSON_INVALID_USERNAME,
    DUMMYJSON_INVALID_PASSWORD,
)
from utils.assertions import assert_status_code, assert_json_key_exists


@pytest.mark.api
@pytest.mark.smoke
class TestLogin:
    """Tests for POST /auth/login."""

    def test_login_with_valid_credentials_returns_token(self, auth_client):
        """Verify that logging in with valid credentials returns an access token."""
        payload = {
            "username": DUMMYJSON_VALID_USERNAME,
            "password": DUMMYJSON_VALID_PASSWORD,
        }
        response = auth_client.post("/auth/login", json=payload)

        assert_status_code(response, 200)
        assert_json_key_exists(response, "accessToken")
        assert len(response.json()["accessToken"]) > 0

    def test_login_returns_user_profile_data(self, auth_client):
        """Verify that a successful login also returns user profile fields."""
        payload = {
            "username": DUMMYJSON_VALID_USERNAME,
            "password": DUMMYJSON_VALID_PASSWORD,
        }
        response = auth_client.post("/auth/login", json=payload)

        assert_status_code(response, 200)
        body = response.json()
        assert "id" in body
        assert "username" in body
        assert "email" in body
        assert "firstName" in body

    def test_login_with_invalid_password_returns_400(self, auth_client):
        """Verify that a wrong password returns a 400 error."""
        payload = {
            "username": DUMMYJSON_VALID_USERNAME,
            "password": DUMMYJSON_INVALID_PASSWORD,
        }
        response = auth_client.post("/auth/login", json=payload)

        assert_status_code(response, 400)
        assert "message" in response.json()

    def test_login_with_invalid_username_returns_400(self, auth_client):
        """Verify that a nonexistent username returns a 400 error."""
        payload = {
            "username": DUMMYJSON_INVALID_USERNAME,
            "password": DUMMYJSON_VALID_PASSWORD,
        }
        response = auth_client.post("/auth/login", json=payload)

        assert_status_code(response, 400)
        assert "message" in response.json()

    def test_login_without_password_returns_400(self, auth_client):
        """Verify that omitting the password field returns a 400 error."""
        response = auth_client.post(
            "/auth/login", json={"username": DUMMYJSON_VALID_USERNAME}
        )

        assert_status_code(response, 400)

    def test_login_with_empty_body_returns_400(self, auth_client):
        """Verify that sending an empty body to login returns 400."""
        response = auth_client.post("/auth/login", json={})

        assert_status_code(response, 400)


@pytest.mark.api
class TestTokenValidation:
    """Tests for authenticated endpoints using tokens."""

    def test_access_protected_route_with_valid_token(self, auth_client):
        """Verify that a valid token grants access to the authenticated user profile."""
        # First, get a token
        login_payload = {
            "username": DUMMYJSON_VALID_USERNAME,
            "password": DUMMYJSON_VALID_PASSWORD,
        }
        login_resp = auth_client.post("/auth/login", json=login_payload)
        token = login_resp.json()["accessToken"]

        # Use the token to access the protected profile endpoint
        response = auth_client.get(
            "/auth/me",
            headers={"Authorization": f"Bearer {token}"},
        )

        assert_status_code(response, 200)
        assert response.json()["username"] == DUMMYJSON_VALID_USERNAME

    def test_access_protected_route_without_token_returns_error(self, auth_client):
        """Verify that accessing a protected route without a token is rejected.

        We clear session cookies first so the shared client doesn't
        carry over authentication state from prior tests.
        """
        # Clear any cookies/tokens left from previous login calls
        auth_client.session.cookies.clear()
        response = auth_client.get("/auth/me")

        # dummyjson returns 401 for missing auth
        assert response.status_code in (401, 403), (
            f"Expected 401 or 403, got {response.status_code}"
        )

    def test_access_protected_route_with_invalid_token_returns_error(self, auth_client):
        """Verify that an invalid/garbage token is rejected.

        dummyjson returns 500 for malformed tokens because JWT
        parsing fails server-side rather than returning 401.
        """
        response = auth_client.get(
            "/auth/me",
            headers={"Authorization": "Bearer invalid.token.here"},
        )

        # The API should not return 200 for an invalid token
        assert response.status_code != 200, (
            "Expected a non-200 status for an invalid token"
        )
        assert "invalid" in response.json().get("message", "").lower()
