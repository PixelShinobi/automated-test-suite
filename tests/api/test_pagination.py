"""
Tests for pagination and filtering behavior on jsonplaceholder.typicode.com.

jsonplaceholder supports pagination via _start/_limit query params
and filtering via resource field params (e.g., userId=1).
"""

import pytest
from utils.assertions import assert_status_code


@pytest.mark.api
@pytest.mark.smoke
class TestPagination:
    """Tests for GET /posts with pagination parameters."""

    def test_limit_parameter_controls_results_count(self, api_client):
        """Verify that _limit restricts the number of returned items."""
        response = api_client.get("/posts", params={"_limit": 5})

        assert_status_code(response, 200)
        posts = response.json()
        assert len(posts) == 5

    def test_start_parameter_offsets_results(self, api_client):
        """Verify that _start skips the specified number of items.

        Requesting _start=10&_limit=5 should return posts starting at id=11.
        """
        response = api_client.get("/posts", params={"_start": 10, "_limit": 5})

        assert_status_code(response, 200)
        posts = response.json()
        assert len(posts) == 5
        # Posts should start at id 11 (0-indexed offset of 10)
        assert posts[0]["id"] == 11

    def test_pagination_returns_different_slices(self, api_client):
        """Verify that different _start values return non-overlapping results."""
        resp_page1 = api_client.get("/posts", params={"_start": 0, "_limit": 5})
        resp_page2 = api_client.get("/posts", params={"_start": 5, "_limit": 5})

        assert_status_code(resp_page1, 200)
        assert_status_code(resp_page2, 200)

        ids_page1 = {p["id"] for p in resp_page1.json()}
        ids_page2 = {p["id"] for p in resp_page2.json()}

        assert ids_page1.isdisjoint(ids_page2), (
            "Different pages should contain different posts"
        )

    def test_out_of_range_offset_returns_empty_list(self, api_client):
        """Verify that requesting beyond the last item returns an empty array."""
        response = api_client.get("/posts", params={"_start": 9999, "_limit": 10})

        assert_status_code(response, 200)
        assert response.json() == []

    def test_filter_posts_by_user_id(self, api_client):
        """Verify filtering posts by userId returns only that user's posts."""
        response = api_client.get("/posts", params={"userId": 1})

        assert_status_code(response, 200)
        posts = response.json()
        assert len(posts) > 0
        for post in posts:
            assert post["userId"] == 1, (
                f"Expected userId=1, got {post['userId']}"
            )

    def test_nested_resource_filtering(self, api_client):
        """Verify fetching comments for a specific post via nested route."""
        response = api_client.get("/posts/1/comments")

        assert_status_code(response, 200)
        comments = response.json()
        assert len(comments) > 0
        for comment in comments:
            assert comment["postId"] == 1
