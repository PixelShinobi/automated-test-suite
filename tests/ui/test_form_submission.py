"""
UI tests for form interactions on the-internet.herokuapp.com.

Covers checkbox toggling, dropdown selection, and dynamic element
manipulation to demonstrate form-handling automation.
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


@pytest.mark.ui
class TestCheckboxes:
    """Tests for the /checkboxes page."""

    CHECKBOX_URL = "https://the-internet.herokuapp.com/checkboxes"

    def test_checkbox_can_be_toggled(self, browser):
        """Verify that clicking a checkbox changes its checked state."""
        browser.get(self.CHECKBOX_URL)
        page = BasePage(browser)

        checkboxes = page.find_all((By.CSS_SELECTOR, "input[type='checkbox']"))
        assert len(checkboxes) == 2, "Expected 2 checkboxes on the page"

        # Record initial state of the first checkbox, then toggle it
        initial_state = checkboxes[0].is_selected()
        checkboxes[0].click()
        assert checkboxes[0].is_selected() != initial_state

    def test_second_checkbox_is_checked_by_default(self, browser):
        """Verify that the second checkbox starts in a checked state."""
        browser.get(self.CHECKBOX_URL)
        page = BasePage(browser)

        checkboxes = page.find_all((By.CSS_SELECTOR, "input[type='checkbox']"))
        assert checkboxes[1].is_selected(), "Second checkbox should be checked by default"


@pytest.mark.ui
class TestDropdown:
    """Tests for the /dropdown page."""

    DROPDOWN_URL = "https://the-internet.herokuapp.com/dropdown"

    def test_dropdown_selection_persists(self, browser):
        """Verify that selecting a dropdown option updates the selected value."""
        browser.get(self.DROPDOWN_URL)

        dropdown = Select(browser.find_element(By.ID, "dropdown"))

        dropdown.select_by_visible_text("Option 1")
        assert dropdown.first_selected_option.text == "Option 1"

        dropdown.select_by_visible_text("Option 2")
        assert dropdown.first_selected_option.text == "Option 2"

    def test_dropdown_has_expected_options(self, browser):
        """Verify the dropdown contains the expected set of options."""
        browser.get(self.DROPDOWN_URL)

        dropdown = Select(browser.find_element(By.ID, "dropdown"))
        option_texts = [opt.text for opt in dropdown.options]

        assert "Option 1" in option_texts
        assert "Option 2" in option_texts


@pytest.mark.ui
class TestAddRemoveElements:
    """Tests for the /add_remove_elements/ page."""

    ADD_REMOVE_URL = "https://the-internet.herokuapp.com/add_remove_elements/"

    def test_add_element_increases_count(self, browser):
        """Verify that clicking 'Add Element' creates a new Delete button."""
        browser.get(self.ADD_REMOVE_URL)
        page = BasePage(browser)

        add_button = (By.CSS_SELECTOR, "button[onclick='addElement()']")
        page.click(add_button)

        delete_buttons = browser.find_elements(By.CSS_SELECTOR, ".added-manually")
        assert len(delete_buttons) == 1

        # Add another
        page.click(add_button)
        delete_buttons = browser.find_elements(By.CSS_SELECTOR, ".added-manually")
        assert len(delete_buttons) == 2

    def test_remove_element_decreases_count(self, browser):
        """Verify that clicking a Delete button removes it from the page."""
        browser.get(self.ADD_REMOVE_URL)
        page = BasePage(browser)

        add_button = (By.CSS_SELECTOR, "button[onclick='addElement()']")
        # Add two elements
        page.click(add_button)
        page.click(add_button)

        delete_buttons = browser.find_elements(By.CSS_SELECTOR, ".added-manually")
        assert len(delete_buttons) == 2

        # Remove one
        delete_buttons[0].click()
        remaining = browser.find_elements(By.CSS_SELECTOR, ".added-manually")
        assert len(remaining) == 1
