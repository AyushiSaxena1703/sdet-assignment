"""Checkout Step One Page object for the SauceDemo application.

This page represents the first checkout step at /checkout-step-one.html.
Users enter their first name, last name, and zip/postal code.
"""

from selenium.webdriver.common.by import By

from tests.base.web_actions import BasePage

_locators = {
    "checkout_container": (By.ID, "checkout_info_container"),
    "first_name": (By.ID, "first-name"),
    "last_name": (By.ID, "last-name"),
    "postal_code": (By.ID, "postal-code"),
    "continue_button": (By.ID, "continue"),
    "cancel_button": (By.ID, "cancel"),
    "error_message": (By.CSS_SELECTOR, "[data-test='error']"),
}

class CheckoutStepOnePage(BasePage):
    """Page object for Checkout Step One."""

    def __init__(self, browser):
        super().__init__(browser)

    def is_loaded(self) -> bool:
        """Check if checkout step one page is loaded."""
        return self.is_element_visible(
            _locators["checkout_container"]
        )

    def enter_checkout_information(
        self,
        first_name: str,
        last_name: str,
        postal_code: str,
    ) -> None:
        """Enter checkout information."""

        if first_name:
            self.send_keys(
                _locators["first_name"],
                first_name,
                "First Name",
            )

        if last_name:
            self.send_keys(
                _locators["last_name"],
                last_name,
                "Last Name",
            )

        if postal_code:
            self.send_keys(
                _locators["postal_code"],
                postal_code,
                "Postal Code",
            )

        self.click(
            _locators["continue_button"],
            "Continue button",
        )

    def cancel_checkout(self) -> None:
        """Cancel checkout."""
        self.click(
            _locators["cancel_button"],
            "Cancel button",
        )

    def get_error_message(self) -> str:
        """Return checkout validation error."""
        return self.get_text(
            _locators["error_message"],
            "Checkout error",
        )

    def is_error_displayed(self) -> bool:
        """Return True if validation error is displayed."""
        return self.is_element_visible(
            _locators["error_message"]
        )