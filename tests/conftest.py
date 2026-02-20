"""
Shared pytest fixtures for the entire test suite.

Provides:
- API clients configured for jsonplaceholder and dummyjson
- Selenium WebDriver configured for headless Chrome
- Page Object instances ready for UI tests
"""

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from utils.api_client import APIClient
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


# -- Constants --

JSONPLACEHOLDER_BASE_URL = "https://jsonplaceholder.typicode.com"
DUMMYJSON_BASE_URL = "https://dummyjson.com"
UI_BASE_URL = "https://the-internet.herokuapp.com"


# -- API Fixtures --

@pytest.fixture(scope="session")
def api_client():
    """Session-scoped API client for jsonplaceholder.typicode.com.

    Used for users CRUD, posts CRUD, and pagination tests.
    Reuses the same TCP connection across all tests in the session.
    """
    client = APIClient(JSONPLACEHOLDER_BASE_URL)
    yield client
    client.close()


@pytest.fixture(scope="session")
def auth_client():
    """Session-scoped API client for dummyjson.com.

    Used for authentication tests (login, token validation).
    """
    client = APIClient(DUMMYJSON_BASE_URL)
    yield client
    client.close()


# -- Browser / UI Fixtures --

@pytest.fixture
def browser():
    """Function-scoped headless Chrome WebDriver.

    Each test gets a fresh browser instance to ensure isolation.
    The browser is quit after the test finishes regardless of outcome.
    """
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)

    yield driver

    driver.quit()


@pytest.fixture
def login_page(browser):
    """Return a LoginPage instance already tied to the browser."""
    return LoginPage(browser)


@pytest.fixture
def dashboard_page(browser):
    """Return a DashboardPage instance already tied to the browser."""
    return DashboardPage(browser)


# -- Convenience Fixtures --

@pytest.fixture
def base_url():
    """Return the base URL for the Heroku test site."""
    return UI_BASE_URL
