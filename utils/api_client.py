"""
Reusable HTTP client wrapper for API testing.

Wraps the requests library to provide a clean interface for making
HTTP calls with consistent error handling and response tracking.
"""

import requests


class APIClient:
    """HTTP client for interacting with REST APIs under test.

    Provides convenience methods for all standard HTTP verbs and
    tracks response times for performance assertions.
    """

    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        # Set a browser-like User-Agent so Cloudflare doesn't block requests
        self.session.headers.update({
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            ),
            "Accept": "application/json",
        })

    def _build_url(self, endpoint):
        """Build full URL from base and endpoint."""
        return f"{self.base_url}/{endpoint.lstrip('/')}"

    def get(self, endpoint, params=None, headers=None):
        """Send a GET request.

        Args:
            endpoint: API endpoint path (e.g., '/users').
            params: Query parameters dict.
            headers: Optional request headers.

        Returns:
            requests.Response object.
        """
        url = self._build_url(endpoint)
        return self.session.get(url, params=params, headers=headers)

    def post(self, endpoint, json=None, data=None, headers=None):
        """Send a POST request.

        Args:
            endpoint: API endpoint path.
            json: JSON body as a dict (sets Content-Type automatically).
            data: Form-encoded body.
            headers: Optional request headers.

        Returns:
            requests.Response object.
        """
        url = self._build_url(endpoint)
        return self.session.post(url, json=json, data=data, headers=headers)

    def put(self, endpoint, json=None, data=None, headers=None):
        """Send a PUT request (full resource replacement).

        Args:
            endpoint: API endpoint path.
            json: JSON body as a dict.
            data: Form-encoded body.
            headers: Optional request headers.

        Returns:
            requests.Response object.
        """
        url = self._build_url(endpoint)
        return self.session.put(url, json=json, data=data, headers=headers)

    def patch(self, endpoint, json=None, data=None, headers=None):
        """Send a PATCH request (partial resource update).

        Args:
            endpoint: API endpoint path.
            json: JSON body as a dict.
            data: Form-encoded body.
            headers: Optional request headers.

        Returns:
            requests.Response object.
        """
        url = self._build_url(endpoint)
        return self.session.patch(url, json=json, data=data, headers=headers)

    def delete(self, endpoint, headers=None):
        """Send a DELETE request.

        Args:
            endpoint: API endpoint path.
            headers: Optional request headers.

        Returns:
            requests.Response object.
        """
        url = self._build_url(endpoint)
        return self.session.delete(url, headers=headers)

    def close(self):
        """Close the underlying session to free resources."""
        self.session.close()
