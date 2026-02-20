"""
UI tests for page navigation on the-internet.herokuapp.com.

Verifies that pages load correctly, titles are accurate, and
navigation links are functional.
"""

import pytest
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


@pytest.mark.ui
@pytest.mark.smoke
class TestNavigation:
    """Tests for site navigation and page loading."""

    BASE_URL = "https://the-internet.herokuapp.com"

    def test_homepage_has_correct_title(self, browser):
        """Verify the homepage loads with the expected page title."""
        browser.get(self.BASE_URL)

        assert "The Internet" in browser.title

    def test_homepage_displays_available_examples(self, browser):
        """Verify the homepage lists links to test pages."""
        browser.get(self.BASE_URL)
        page = BasePage(browser)

        links = page.find_all((By.CSS_SELECTOR, "#content ul li a"))
        # The homepage should have many example links
        assert len(links) > 10, (
            f"Expected many example links, found {len(links)}"
        )

    def test_navigation_to_login_page_works(self, browser):
        """Verify clicking the 'Form Authentication' link loads the login page."""
        browser.get(self.BASE_URL)
        page = BasePage(browser)

        # Find and click the Form Authentication link
        link = page.find((By.LINK_TEXT, "Form Authentication"))
        link.click()

        assert "/login" in browser.current_url
        heading = page.get_text((By.TAG_NAME, "h2"))
        assert "Login Page" in heading

    def test_navigation_to_checkboxes_page_works(self, browser):
        """Verify navigating to the checkboxes page loads correctly."""
        browser.get(f"{self.BASE_URL}/checkboxes")
        page = BasePage(browser)

        heading = page.get_text((By.TAG_NAME, "h3"))
        assert "Checkboxes" in heading

    def test_broken_images_page_loads_successfully(self, browser):
        """Verify the broken images page loads without crashing.

        This page intentionally contains broken images; we just confirm
        the page itself renders and displays image elements.
        """
        browser.get(f"{self.BASE_URL}/broken_images")
        page = BasePage(browser)

        heading = page.get_text((By.TAG_NAME, "h3"))
        assert "Broken Images" in heading

        images = page.find_all((By.TAG_NAME, "img"))
        assert len(images) > 0, "Expected image elements on the page"
