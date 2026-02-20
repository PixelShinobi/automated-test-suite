"""
Tests for the Posts CRUD endpoints on jsonplaceholder.typicode.com.

Covers listing, fetching, creating, updating, and deleting posts
to demonstrate full CRUD test coverage on a second resource type.
"""

import pytest
from utils.test_data import generate_post
from utils.assertions import (
    assert_status_code,
    assert_list_not_empty,
)


@pytest.mark.api
class TestListPosts:
    """Tests for GET /posts (list endpoint)."""

    def test_list_posts_returns_all_posts(self, api_client):
        """Verify listing posts returns a non-empty array."""
        response = api_client.get("/posts")

        assert_status_code(response, 200)
        posts = response.json()
        assert_list_not_empty(posts, label="posts list")

    def test_list_posts_returns_100_posts(self, api_client):
        """Verify the API returns exactly 100 posts (jsonplaceholder default)."""
        response = api_client.get("/posts")

        assert_status_code(response, 200)
        posts = response.json()
        assert len(posts) == 100, f"Expected 100 posts, got {len(posts)}"

    def test_each_post_has_expected_fields(self, api_client):
        """Verify that each post includes userId, id, title, and body."""
        response = api_client.get("/posts")

        assert_status_code(response, 200)
        post = response.json()[0]
        assert "userId" in post
        assert "id" in post
        assert "title" in post
        assert "body" in post


@pytest.mark.api
class TestGetSinglePost:
    """Tests for GET /posts/{id}."""

    def test_get_single_post_returns_correct_data(self, api_client):
        """Verify fetching a known post returns its full data."""
        response = api_client.get("/posts/1")

        assert_status_code(response, 200)
        post = response.json()
        assert post["id"] == 1
        assert post["userId"] == 1
        assert "title" in post
        assert "body" in post

    def test_get_nonexistent_post_returns_404(self, api_client):
        """Verify requesting a post ID that doesn't exist returns 404."""
        response = api_client.get("/posts/9999")
        assert_status_code(response, 404)


@pytest.mark.api
class TestCreatePost:
    """Tests for POST /posts."""

    def test_create_post_returns_201_with_post_data(self, api_client):
        """Verify creating a post returns 201 and echoes back the submitted data."""
        payload = generate_post()
        response = api_client.post("/posts", json=payload)

        assert_status_code(response, 201)
        body = response.json()
        assert body["title"] == payload["title"]
        assert body["body"] == payload["body"]
        assert body["userId"] == payload["userId"]
        assert "id" in body


@pytest.mark.api
class TestUpdatePost:
    """Tests for PUT /posts/{id}."""

    def test_update_post_with_put_returns_200(self, api_client):
        """Verify full update via PUT returns the updated fields."""
        payload = {
            "id": 1,
            "title": "Updated Title",
            "body": "Updated body content",
            "userId": 1,
        }
        response = api_client.put("/posts/1", json=payload)

        assert_status_code(response, 200)
        body = response.json()
        assert body["title"] == "Updated Title"


@pytest.mark.api
class TestDeletePost:
    """Tests for DELETE /posts/{id}."""

    def test_delete_post_returns_200(self, api_client):
        """Verify deleting a post returns 200."""
        response = api_client.delete("/posts/1")
        assert_status_code(response, 200)
