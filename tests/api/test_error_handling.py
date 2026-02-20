"""
Tests for API error handling behavior.

Validates that the APIs return appropriate status codes and error
messages for various invalid request scenarios across both
jsonplaceholder and dummyjson.
"""

import pytest
from utils.assertions import assert_status_code


@pytest.mark.api
class TestNotFoundErrors:
    """Tests verifying 404 behavior for missing resources."""

    def test_nonexistent_user_returns_404(self, api_client):
        """Verify that a missing user ID returns 404."""
        response = api_client.get("/users/99999")
        assert_status_code(response, 404)

    def test_nonexistent_post_returns_404(self, api_client):
        """Verify that a missing post ID returns 404."""
        response = api_client.get("/posts/99999")
        assert_status_code(response, 404)

    def test_nonexistent_comment_returns_404(self, api_client):
        """Verify that a missing comment ID returns 404."""
        response = api_client.get("/comments/99999")
        assert_status_code(response, 404)


@pytest.mark.api
class TestAuthErrors:
    """Tests verifying error behavior on the dummyjson auth endpoint."""

    def test_login_missing_username_returns_400(self, auth_client):
        """Verify login without username returns 400 with an error message."""
        response = auth_client.post(
            "/auth/login", json={"password": "anypassword"}
        )

        assert_status_code(response, 400)
        body = response.json()
        assert "message" in body

    def test_login_missing_password_returns_400(self, auth_client):
        """Verify login without password returns 400 with an error message."""
        response = auth_client.post(
            "/auth/login", json={"username": "emilys"}
        )

        assert_status_code(response, 400)

    def test_login_empty_body_returns_400(self, auth_client):
        """Verify that sending an empty JSON body to login returns 400."""
        response = auth_client.post("/auth/login", json={})

        assert_status_code(response, 400)

    def test_protected_route_without_auth_returns_error(self, auth_client):
        """Verify that accessing a protected route without any token is rejected."""
        auth_client.session.cookies.clear()
        response = auth_client.get("/auth/me")
        assert response.status_code in (401, 403), (
            f"Expected 401 or 403, got {response.status_code}"
        )
