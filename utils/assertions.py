"""
Custom assertion helpers for clearer test failures.

These wrappers produce more descriptive error messages than raw asserts
and encapsulate common validation patterns used across the test suite.
"""

import re


def assert_status_code(response, expected):
    """Assert that the HTTP response has the expected status code.

    Args:
        response: requests.Response object.
        expected: Integer status code (e.g., 200, 404).
    """
    actual = response.status_code
    assert actual == expected, (
        f"Expected status {expected}, got {actual}. "
        f"Response body: {response.text[:500]}"
    )


def assert_json_key_exists(response, key):
    """Assert that a key exists in the JSON response body.

    Args:
        response: requests.Response object.
        key: String key expected in the top-level JSON object.
    """
    data = response.json()
    assert key in data, (
        f"Expected key '{key}' not found in response. "
        f"Available keys: {list(data.keys())}"
    )


def assert_json_value(response, key, expected_value):
    """Assert that a specific key in the JSON response has the expected value.

    Args:
        response: requests.Response object.
        key: String key in the JSON body.
        expected_value: The value the key should hold.
    """
    data = response.json()
    assert key in data, f"Key '{key}' not found in response."
    actual = data[key]
    assert actual == expected_value, (
        f"Expected '{key}' to be {expected_value!r}, got {actual!r}"
    )


def assert_response_time(response, max_ms):
    """Assert that the response was received within the time limit.

    Args:
        response: requests.Response object.
        max_ms: Maximum acceptable response time in milliseconds.
    """
    elapsed_ms = response.elapsed.total_seconds() * 1000
    assert elapsed_ms < max_ms, (
        f"Response took {elapsed_ms:.0f}ms, exceeding limit of {max_ms}ms"
    )


def assert_valid_email(email):
    """Assert that a string matches a basic email format.

    Args:
        email: String to validate.
    """
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    assert re.match(pattern, email), f"Invalid email format: {email}"


def assert_valid_url(url):
    """Assert that a string is a valid HTTP/HTTPS URL.

    Args:
        url: String to validate.
    """
    pattern = r"^https?://.+"
    assert re.match(pattern, url), f"Invalid URL format: {url}"


def assert_list_not_empty(data, label="list"):
    """Assert that a list is not empty.

    Args:
        data: The list to check.
        label: Descriptive label for error messages.
    """
    assert isinstance(data, list), f"Expected {label} to be a list, got {type(data)}"
    assert len(data) > 0, f"Expected {label} to be non-empty"


def assert_valid_hex_color(color_string):
    """Assert that a string is a valid hex color code (e.g., '#123abc').

    Args:
        color_string: String to validate.
    """
    pattern = r"^#[0-9a-fA-F]{6}$"
    assert re.match(pattern, color_string), (
        f"Invalid hex color: {color_string}"
    )
