"""
Page Object for the Heroku login page.

Maps to: https://the-internet.herokuapp.com/login
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Represents the login page at /login on the-internet.herokuapp.com."""

    URL = "https://the-internet.herokuapp.com/login"

    # Locators
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    FLASH_MESSAGE = (By.ID, "flash")
    HEADING = (By.TAG_NAME, "h2")

    def navigate(self):
        """Open the login page in the browser."""
        self.navigate_to(self.URL)

    def login(self, username, password):
        """Fill in credentials and submit the login form.

        Args:
            username: Username string.
            password: Password string.
        """
        self.type_text(self.USERNAME_INPUT, username)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def get_flash_message(self):
        """Return the text of the flash notification banner."""
        return self.get_text(self.FLASH_MESSAGE)

    def get_heading(self):
        """Return the page heading text."""
        return self.get_text(self.HEADING)

    def is_login_button_displayed(self):
        """Check if the Login button is visible (confirms we're on the login page)."""
        return self.is_displayed(self.LOGIN_BUTTON)
