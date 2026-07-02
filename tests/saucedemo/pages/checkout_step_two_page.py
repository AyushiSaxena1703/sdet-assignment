from selenium.webdriver.common.by import By

from tests.base.web_actions import BasePage

_locators = {
    "checkout_summary": (By.ID, "checkout_summary_container"),
    "summary_subtotal": (By.CLASS_NAME, "summary_subtotal_label"),
    "summary_tax": (By.CLASS_NAME, "summary_tax_label"),
    "summary_total": (By.CLASS_NAME, "summary_total_label"),
    "finish_button": (By.ID, "finish"),
    "cancel_button": (By.ID, "cancel"),
}


class CheckoutStepTwoPage(BasePage):
    """Page object for Checkout Step Two."""

    def __init__(self, browser):
        super().__init__(browser)

    def is_loaded(self) -> bool:
        """Check if checkout step two page is loaded."""
        return self.is_element_visible(
            _locators["checkout_summary"]
        )

    def get_item_total(self) -> str:
        """Return the item subtotal."""
        return self.get_text(
            _locators["summary_subtotal"],
            "Item subtotal",
        )

    def get_tax(self) -> str:
        """Return the tax amount."""
        return self.get_text(
            _locators["summary_tax"],
            "Tax",
        )

    def get_total(self) -> str:
        """Return the total amount."""
        return self.get_text(
            _locators["summary_total"],
            "Total",
        )

    def finish_checkout(self) -> None:
        """Complete the checkout."""
        self.click(
            _locators["finish_button"],
            "Finish button",
        )

    def cancel_checkout(self) -> None:
        """Cancel checkout."""
        self.click(
            _locators["cancel_button"],
            "Cancel button",
        )