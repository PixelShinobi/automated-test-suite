"""
Data integrity tests for jsonplaceholder.typicode.com API responses.

Validates that returned data meets business rules: required fields
are present, data types are correct, and values fall within
expected constraints.
"""

import pytest
from utils.assertions import assert_valid_email


@pytest.mark.api
class TestUserDataIntegrity:
    """Verify the integrity of user data returned by the API."""

    def test_user_has_all_required_fields(self, api_client):
        """Verify every user in the list contains all required profile fields."""
        response = api_client.get("/users")
        users = response.json()

        required_fields = {"id", "name", "username", "email", "phone", "website"}

        for user in users:
            missing = required_fields - set(user.keys())
            assert not missing, (
                f"User {user.get('id', '?')} missing fields: {missing}"
            )

    def test_user_email_format_is_valid(self, api_client):
        """Verify that every user's email matches a valid email pattern."""
        response = api_client.get("/users")
        users = response.json()

        for user in users:
            assert_valid_email(user["email"])

    def test_user_id_is_positive_integer(self, api_client):
        """Verify that user IDs are positive integers (no zero, no negatives)."""
        response = api_client.get("/users")
        users = response.json()

        for user in users:
            assert isinstance(user["id"], int), (
                f"User ID should be int, got {type(user['id'])}"
            )
            assert user["id"] > 0, f"User ID should be positive, got {user['id']}"

    def test_user_ids_are_sequential(self, api_client):
        """Verify that user IDs form a sequential range from 1 to N."""
        response = api_client.get("/users")
        users = response.json()

        ids = [u["id"] for u in users]
        expected = list(range(1, len(ids) + 1))
        assert ids == expected, f"Expected sequential IDs {expected}, got {ids}"

    def test_user_names_are_non_empty_strings(self, api_client):
        """Verify that name and username are non-empty strings for all users."""
        response = api_client.get("/users")
        users = response.json()

        for user in users:
            assert isinstance(user["name"], str) and len(user["name"]) > 0, (
                f"User {user['id']}: name should be non-empty string"
            )
            assert isinstance(user["username"], str) and len(user["username"]) > 0, (
                f"User {user['id']}: username should be non-empty string"
            )

    def test_user_address_has_geo_coordinates(self, api_client):
        """Verify that each user's address includes lat/lng geo coordinates."""
        response = api_client.get("/users")
        users = response.json()

        for user in users:
            geo = user["address"]["geo"]
            assert "lat" in geo, f"User {user['id']}: missing lat"
            assert "lng" in geo, f"User {user['id']}: missing lng"
            # Coordinates should be parseable as floats
            float(geo["lat"])
            float(geo["lng"])


@pytest.mark.api
class TestPostDataIntegrity:
    """Verify the integrity of post data from /posts."""

    def test_post_has_all_required_fields(self, api_client):
        """Verify every post includes userId, id, title, and body."""
        response = api_client.get("/posts", params={"_limit": 20})
        posts = response.json()

        required_fields = {"userId", "id", "title", "body"}

        for post in posts:
            missing = required_fields - set(post.keys())
            assert not missing, (
                f"Post {post.get('id', '?')} missing fields: {missing}"
            )

    def test_post_user_ids_are_valid(self, api_client):
        """Verify that every post's userId references an existing user (1-10)."""
        response = api_client.get("/posts")
        posts = response.json()

        for post in posts:
            assert 1 <= post["userId"] <= 10, (
                f"Post {post['id']} has invalid userId: {post['userId']}"
            )

    def test_post_ids_are_unique(self, api_client):
        """Verify that no two posts share the same ID."""
        response = api_client.get("/posts")
        posts = response.json()

        ids = [p["id"] for p in posts]
        assert len(ids) == len(set(ids)), "Post IDs should be unique"
