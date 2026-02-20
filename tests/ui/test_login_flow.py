"""
UI tests for the login flow on the-internet.herokuapp.com.

Uses Page Object Model to test valid login, invalid credentials,
empty fields, and logout functionality.
"""

import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utils.test_data import (
    HEROKU_VALID_USERNAME,
    HEROKU_VALID_PASSWORD,
    HEROKU_INVALID_USERNAME,
    HEROKU_INVALID_PASSWORD,
)


@pytest.mark.ui
@pytest.mark.smoke
class TestLoginFlow:
    """End-to-end login tests covering success and failure paths."""

    def test_login_with_valid_credentials_redirects_to_secure(self, browser):
        """Verify that valid credentials redirect to the secure area page."""
        login_page = LoginPage(browser)
        login_page.navigate()
        login_page.login(HEROKU_VALID_USERNAME, HEROKU_VALID_PASSWORD)

        # Wait for the URL to change to /secure before interacting with new page
        WebDriverWait(browser, 10).until(EC.url_contains("/secure"))

        dashboard = DashboardPage(browser)
        assert "Secure Area" in dashboard.get_heading()
        assert "/secure" in dashboard.get_current_url()

    def test_login_with_valid_credentials_shows_success_flash(self, browser):
        """Verify that a success flash message appears after valid login."""
        login_page = LoginPage(browser)
        login_page.navigate()
        login_page.login(HEROKU_VALID_USERNAME, HEROKU_VALID_PASSWORD)

        dashboard = DashboardPage(browser)
        flash = dashboard.get_flash_message()
        assert "You logged into a secure area!" in flash

    def test_login_with_invalid_username_shows_error(self, browser):
        """Verify that an invalid username shows an error flash message."""
        login_page = LoginPage(browser)
        login_page.navigate()
        login_page.login(HEROKU_INVALID_USERNAME, HEROKU_VALID_PASSWORD)

        flash = login_page.get_flash_message()
        assert "Your username is invalid!" in flash

    def test_login_with_invalid_password_shows_error(self, browser):
        """Verify that an invalid password shows an error flash message."""
        login_page = LoginPage(browser)
        login_page.navigate()
        login_page.login(HEROKU_VALID_USERNAME, HEROKU_INVALID_PASSWORD)

        flash = login_page.get_flash_message()
        assert "Your password is invalid!" in flash

    def test_login_with_empty_fields_shows_error(self, browser):
        """Verify that submitting empty credentials shows an error."""
        login_page = LoginPage(browser)
        login_page.navigate()
        login_page.login("", "")

        flash = login_page.get_flash_message()
        assert "Your username is invalid!" in flash


@pytest.mark.ui
class TestLogout:
    """Tests for the logout functionality."""

    def test_logout_redirects_to_login_page(self, browser):
        """Verify that clicking Logout returns the user to the login page."""
        # First, log in
        login_page = LoginPage(browser)
        login_page.navigate()
        login_page.login(HEROKU_VALID_USERNAME, HEROKU_VALID_PASSWORD)

        # Then log out
        dashboard = DashboardPage(browser)
        dashboard.logout()

        # Should be back on the login page
        assert "/login" in login_page.get_current_url()
        assert login_page.is_login_button_displayed()
