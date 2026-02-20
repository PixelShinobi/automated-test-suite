"""
Tests for the Users CRUD endpoints on jsonplaceholder.typicode.com.

Covers listing, fetching, creating, updating, and deleting users
to verify the API behaves according to its contract.
"""

import pytest
from utils.test_data import generate_user, generate_user_update
from utils.assertions import (
    assert_status_code,
    assert_list_not_empty,
)


@pytest.mark.api
@pytest.mark.smoke
class TestListUsers:
    """Tests for GET /users (list endpoint)."""

    def test_list_users_returns_all_users(self, api_client):
        """Verify that listing users returns a non-empty array."""
        response = api_client.get("/users")

        assert_status_code(response, 200)
        users = response.json()
        assert_list_not_empty(users, label="users list")

    def test_list_users_returns_ten_users(self, api_client):
        """Verify the API returns exactly 10 users (jsonplaceholder has 10)."""
        response = api_client.get("/users")

        assert_status_code(response, 200)
        users = response.json()
        assert len(users) == 10, f"Expected 10 users, got {len(users)}"


@pytest.mark.api
@pytest.mark.smoke
class TestGetSingleUser:
    """Tests for GET /users/{id} (single user)."""

    def test_get_single_user_returns_correct_data(self, api_client):
        """Verify fetching a known user returns their full profile."""
        response = api_client.get("/users/1")

        assert_status_code(response, 200)
        user = response.json()
        assert user["id"] == 1
        assert "name" in user
        assert "email" in user
        assert "username" in user
        assert "address" in user

    def test_get_nonexistent_user_returns_404(self, api_client):
        """Verify requesting a user ID that doesn't exist returns 404."""
        response = api_client.get("/users/9999")
        assert_status_code(response, 404)


@pytest.mark.api
class TestCreateUser:
    """Tests for POST /users."""

    def test_create_user_returns_201_with_user_data(self, api_client):
        """Verify creating a user returns 201 and echoes back the submitted data."""
        payload = generate_user()
        response = api_client.post("/users", json=payload)

        assert_status_code(response, 201)
        body = response.json()
        assert body["name"] == payload["name"]
        assert body["email"] == payload["email"]
        # The API assigns an id
        assert "id" in body

    def test_create_user_with_only_name_succeeds(self, api_client):
        """Verify that creating a user with partial data still returns 201."""
        response = api_client.post("/users", json={"name": "Solo Name"})

        assert_status_code(response, 201)
        assert response.json()["name"] == "Solo Name"


@pytest.mark.api
class TestUpdateUser:
    """Tests for PUT and PATCH /users/{id}."""

    def test_update_user_with_put_returns_200(self, api_client):
        """Verify full update via PUT returns the updated fields."""
        payload = generate_user_update()
        response = api_client.put("/users/1", json=payload)

        assert_status_code(response, 200)
        body = response.json()
        assert body["name"] == payload["name"]
        assert body["email"] == payload["email"]

    def test_update_user_with_patch_returns_200(self, api_client):
        """Verify partial update via PATCH returns the updated field."""
        payload = {"name": "Patched Name"}
        response = api_client.patch("/users/1", json=payload)

        assert_status_code(response, 200)
        assert response.json()["name"] == payload["name"]


@pytest.mark.api
class TestDeleteUser:
    """Tests for DELETE /users/{id}."""

    def test_delete_user_returns_200(self, api_client):
        """Verify deleting a user returns 200.

        jsonplaceholder returns 200 (not 204) for deletes.
        """
        response = api_client.delete("/users/1")
        assert_status_code(response, 200)
