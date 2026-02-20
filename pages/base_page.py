"""
Base Page Object providing common browser interactions.

All page objects inherit from this class to get consistent
wait strategies and element interaction methods.
"""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """Base class for all Page Objects.

    Encapsulates common Selenium operations with explicit waits
    so individual page objects stay focused on page-specific logic.
    """

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def find(self, locator):
        """Wait for an element to be present and return it.

        Args:
            locator: Tuple of (By strategy, selector string).

        Returns:
            WebElement once located.
        """
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_all(self, locator):
        """Wait for at least one element and return all matches.

        Args:
            locator: Tuple of (By strategy, selector string).

        Returns:
            List of WebElements.
        """
        self.wait.until(EC.presence_of_element_located(locator))
        return self.driver.find_elements(*locator)

    def click(self, locator):
        """Wait for an element to be clickable, then click it.

        Args:
            locator: Tuple of (By strategy, selector string).
        """
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text):
        """Clear a field and type text into it.

        Args:
            locator: Tuple of (By strategy, selector string).
            text: String to enter into the field.
        """
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """Get the visible text of an element.

        Args:
            locator: Tuple of (By strategy, selector string).

        Returns:
            String of the element's visible text.
        """
        return self.find(locator).text

    def is_displayed(self, locator):
        """Check whether an element is visible on the page.

        Args:
            locator: Tuple of (By strategy, selector string).

        Returns:
            True if element is displayed, False otherwise.
        """
        try:
            return self.find(locator).is_displayed()
        except Exception:
            return False

    def get_title(self):
        """Return the current page title."""
        return self.driver.title

    def get_current_url(self):
        """Return the current page URL."""
        return self.driver.current_url

    def navigate_to(self, url):
        """Navigate the browser to a URL.

        Args:
            url: Full URL string.
        """
        self.driver.get(url)
