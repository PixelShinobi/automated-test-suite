"""
Page Object for the secure area (dashboard) after login.

Maps to: https://the-internet.herokuapp.com/secure
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class DashboardPage(BasePage):
    """Represents the secure area page shown after successful login."""

    URL = "https://the-internet.herokuapp.com/secure"

    # Locators
    LOGOUT_BUTTON = (By.CSS_SELECTOR, "a.button[href='/logout']")
    FLASH_MESSAGE = (By.ID, "flash")
    HEADING = (By.TAG_NAME, "h2")
    CONTENT = (By.ID, "content")

    def get_heading(self):
        """Return the page heading text (should be 'Secure Area')."""
        return self.get_text(self.HEADING)

    def get_flash_message(self):
        """Return the text of the flash notification banner."""
        return self.get_text(self.FLASH_MESSAGE)

    def logout(self):
        """Click the Logout button to return to the login page."""
        self.click(self.LOGOUT_BUTTON)

    def is_logout_button_displayed(self):
        """Check if the Logout button is visible (confirms we're logged in)."""
        return self.is_displayed(self.LOGOUT_BUTTON)
