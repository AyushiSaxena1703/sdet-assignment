"""Cart Page object for the SauceDemo application.

TODO: Implement this page object.

This page represents the shopping cart at /cart.html.
Users can view cart items, remove products, continue shopping, or proceed
to checkout.

Refer to login_page.py for the patterns you should follow.
"""

from selenium.webdriver.common.by import By

from tests.base.web_actions import BasePage

_locators = {
    "cart_container": (By.ID, "cart_contents_container"),
    "cart_items": (By.CLASS_NAME, "cart_item"),
    "cart_item_names": (By.CLASS_NAME, "inventory_item_name"),
    "cart_item_prices": (By.CLASS_NAME, "inventory_item_price"),
    "checkout_button": (By.ID, "checkout"),
    "continue_shopping_button": (By.ID, "continue-shopping"),
}


class CartPage(BasePage):
    """Page object for the SauceDemo cart page."""

    def __init__(self, browser):
        super().__init__(browser)

    def is_loaded(self) -> bool:
        """Check if the cart page is loaded."""
        return self.is_element_visible(_locators["cart_container"])

    def get_cart_item_names(self) -> list[str]:
        """Return the names of all products in the cart."""
        elements = self.find_all_elements_by_visibility(
            _locators["cart_item_names"]
        )

        if not elements:
            return []

        return [self.get_element_text(element) for element in elements]

    def proceed_to_checkout(self) -> None:
        """Proceed to the checkout page."""
        self.click(
            _locators["checkout_button"],
            "Checkout button"
        )

    def continue_shopping(self) -> None:
        """Return to the inventory page."""
        self.click(
            _locators["continue_shopping_button"],
            "Continue Shopping button"
        )

    def remove_product(self, product_name: str) -> None:
        """Remove a product from the cart."""
        product_id = (
            product_name.lower()
            .replace(" ", "-")
            .replace(".", "")
        )

        locator = (By.ID, f"remove-{product_id}")

        self.click(locator, f"Remove {product_name}")

    def get_cart_item_prices(self) -> list[float]:
        """Return the prices of all products in the cart."""
        elements = self.find_all_elements_by_visibility(
            _locators["cart_item_prices"]
        )

        if not elements:
            return []

        prices = []

        for element in elements:
            price_text = self.get_element_text(element)
            prices.append(float(price_text.replace("$", "")))

        return prices

    def get_cart_item_count(self) -> int:
        """Return the number of products in the cart."""
        return len(self.get_cart_item_names())