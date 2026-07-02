"""Inventory Page object for the SauceDemo application.

TODO: Implement this page object.

This page represents the product listing page at /inventory.html.
Users can view products, sort them, and add/remove items from the cart.

Refer to login_page.py for the patterns you should follow.
"""
from selenium.webdriver.common.by import By

from tests.base.web_actions import BasePage
from selenium.common.exceptions import NoSuchElementException

_locators = {
    "inventory_container": (By.ID, "inventory_container"),
    "product_names": (By.CLASS_NAME, "inventory_item_name"),
    "product_prices": (By.CLASS_NAME, "inventory_item_price"),
    "sort_dropdown": (By.CLASS_NAME, "product_sort_container"),
    "cart_badge": (By.CLASS_NAME, "shopping_cart_badge"),
    "cart_icon": (By.CLASS_NAME, "shopping_cart_link"),


}


class InventoryPage(BasePage):
    """Page object for the SauceDemo inventory page."""

    def __init__(self, browser):
        super().__init__(browser)

    def is_loaded(self) -> bool:
        """Check if the inventory page is fully loaded."""
        return self.is_element_visible(_locators["inventory_container"])

    def get_product_names(self) -> list[str]:
        """Return the names of all products displayed on the inventory page."""
        elements = self.find_all_elements_by_visibility(
            _locators["product_names"]
        )

        if not elements:
            return []

        return [self.get_element_text(element) for element in elements]

    def get_product_prices(self) -> list[float]:
        """Return the prices of all displayed products."""
        elements = self.find_all_elements_by_visibility(
            _locators["product_prices"]
        )

        if not elements:
            return []

        prices = []

        for element in elements:
            price_text = self.get_element_text(element)
            prices.append(float(price_text.replace("$", "")))

        return prices

    def sort_products(self, option: str) -> None:
        """Sort the products using the sort dropdown."""
        self.select_option_by_text(
            _locators["sort_dropdown"],
            option,
            "Sort dropdown"
        )

    def add_product_to_cart(self, product_name: str) -> None:
        """Add the specified product to the shopping cart."""
        product_id = (
            product_name.lower()
            .replace(" ", "-")
            .replace(".", "")
        )

        locator = (By.ID, f"add-to-cart-{product_id}")

        self.click(locator, f"Add {product_name} to cart")



    def remove_product_from_cart(self, product_name: str) -> None:
        """Remove the specified product from the shopping cart."""
        product_id = (
            product_name.lower()
            .replace(" ", "-")
            .replace(".", "")
        )

        locator = (
            By.ID,
            f"remove-{product_id}"
        )

        self.click(locator, f"Remove {product_name}")

    def get_cart_count(self) -> int:
        """Return the number of items displayed in the cart badge."""
        try:
            badge = self.browser.find_element(*_locators["cart_badge"])
            return int(badge.text)
        except (NoSuchElementException, ValueError):
            return 0

    def open_cart(self) -> None:
        """Open the shopping cart page."""
        self.click(
            _locators["cart_icon"],
            "Shopping cart"
        )

    def is_cart_badge_displayed(self) -> bool:
        """Check whether the cart badge is displayed."""
        return self.is_element_visible(_locators["cart_badge"])