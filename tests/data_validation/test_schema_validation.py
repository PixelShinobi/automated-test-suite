"""
JSON response schema validation tests.

Uses jsonschema to verify that API responses conform to the
expected structure, catching contract-breaking changes early.
"""

import pytest
from jsonschema import validate, ValidationError

from utils.test_data import DUMMYJSON_VALID_USERNAME, DUMMYJSON_VALID_PASSWORD


# -- JSON Schemas --

SINGLE_USER_SCHEMA = {
    "type": "object",
    "required": ["id", "name", "username", "email", "address", "phone", "website", "company"],
    "properties": {
        "id": {"type": "integer"},
        "name": {"type": "string"},
        "username": {"type": "string"},
        "email": {"type": "string"},
        "address": {
            "type": "object",
            "required": ["street", "suite", "city", "zipcode", "geo"],
            "properties": {
                "geo": {
                    "type": "object",
                    "required": ["lat", "lng"],
                },
            },
        },
        "phone": {"type": "string"},
        "website": {"type": "string"},
        "company": {
            "type": "object",
            "required": ["name", "catchPhrase", "bs"],
        },
    },
}

POST_SCHEMA = {
    "type": "object",
    "required": ["userId", "id", "title", "body"],
    "properties": {
        "userId": {"type": "integer"},
        "id": {"type": "integer"},
        "title": {"type": "string"},
        "body": {"type": "string"},
    },
}

COMMENT_SCHEMA = {
    "type": "object",
    "required": ["postId", "id", "name", "email", "body"],
    "properties": {
        "postId": {"type": "integer"},
        "id": {"type": "integer"},
        "name": {"type": "string"},
        "email": {"type": "string"},
        "body": {"type": "string"},
    },
}

CREATE_POST_SCHEMA = {
    "type": "object",
    "required": ["title", "body", "userId", "id"],
    "properties": {
        "title": {"type": "string"},
        "body": {"type": "string"},
        "userId": {"type": "integer"},
        "id": {"type": "integer"},
    },
}

LOGIN_RESPONSE_SCHEMA = {
    "type": "object",
    "required": ["accessToken", "id", "username", "email"],
    "properties": {
        "accessToken": {"type": "string", "minLength": 1},
        "id": {"type": "integer"},
        "username": {"type": "string"},
        "email": {"type": "string"},
    },
}


# -- Tests --

@pytest.mark.api
class TestSchemaValidation:
    """Validate API response structures against JSON schemas."""

    def test_single_user_response_matches_schema(self, api_client):
        """Verify GET /users/1 conforms to the single-user schema."""
        response = api_client.get("/users/1")
        assert response.status_code == 200

        try:
            validate(instance=response.json(), schema=SINGLE_USER_SCHEMA)
        except ValidationError as e:
            pytest.fail(f"Schema validation failed: {e.message}")

    def test_post_response_matches_schema(self, api_client):
        """Verify GET /posts/1 conforms to the post schema."""
        response = api_client.get("/posts/1")
        assert response.status_code == 200

        try:
            validate(instance=response.json(), schema=POST_SCHEMA)
        except ValidationError as e:
            pytest.fail(f"Schema validation failed: {e.message}")

    def test_comment_response_matches_schema(self, api_client):
        """Verify GET /comments/1 conforms to the comment schema."""
        response = api_client.get("/comments/1")
        assert response.status_code == 200

        try:
            validate(instance=response.json(), schema=COMMENT_SCHEMA)
        except ValidationError as e:
            pytest.fail(f"Schema validation failed: {e.message}")

    def test_create_post_response_matches_schema(self, api_client):
        """Verify POST /posts response conforms to the create-post schema."""
        payload = {"title": "Schema Test", "body": "Validation body", "userId": 1}
        response = api_client.post("/posts", json=payload)
        assert response.status_code == 201

        try:
            validate(instance=response.json(), schema=CREATE_POST_SCHEMA)
        except ValidationError as e:
            pytest.fail(f"Schema validation failed: {e.message}")

    def test_login_response_matches_schema(self, auth_client):
        """Verify POST /auth/login response conforms to the login schema."""
        payload = {"username": DUMMYJSON_VALID_USERNAME, "password": DUMMYJSON_VALID_PASSWORD}
        response = auth_client.post("/auth/login", json=payload)
        assert response.status_code == 200

        try:
            validate(instance=response.json(), schema=LOGIN_RESPONSE_SCHEMA)
        except ValidationError as e:
            pytest.fail(f"Schema validation failed: {e.message}")
