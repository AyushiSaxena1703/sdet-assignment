"""Checkout Complete Page object for the SauceDemo application.

TODO: Implement this page object.

This page represents the order confirmation at /checkout-complete.html.
Users see a success message and can navigate back to the product listing.

Refer to login_page.py for the patterns you should follow.
"""


from selenium.webdriver.common.by import By

from tests.base.web_actions import BasePage

_locators = {
    "checkout_complete_container": (By.ID, "checkout_complete_container"),
    "complete_header": (By.CLASS_NAME, "complete-header"),
    "complete_text": (By.CLASS_NAME, "complete-text"),
    "back_home_button": (By.ID, "back-to-products"),
}


class CheckoutCompletePage(BasePage):
    """Page object for the Checkout Complete page."""

    def __init__(self, browser):
        super().__init__(browser)

    def is_loaded(self) -> bool:
        """Check if checkout complete page is loaded."""
        return self.is_element_visible(
            _locators["checkout_complete_container"]
        )

    def get_complete_header(self) -> str:
        """Return the success header."""
        return self.get_text(
            _locators["complete_header"],
            "Complete header",
        )

    def get_complete_message(self) -> str:
        """Return the success message."""
        return self.get_text(
            _locators["complete_text"],
            "Complete message",
        )

    def back_home(self) -> None:
        """Navigate back to the inventory page."""
        self.click(
            _locators["back_home_button"],
            "Back Home button",
        )