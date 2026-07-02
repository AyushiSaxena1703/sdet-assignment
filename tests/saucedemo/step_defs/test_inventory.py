"""Step definitions for Inventory feature.

TODO: Implement step definitions for your inventory.feature scenarios.

Refer to test_login.py for the patterns you should follow.
"""
from pytest_bdd import given, when, then, parsers, scenarios

from tests.base.utils.assertion_utils import Assert
from tests.base.utils.logging_utils import Loggen
from tests.saucedemo.pages.login_page import LoginPage
from tests.saucedemo.pages.inventory_page import InventoryPage

scenarios("../features/inventory.feature")

logger = Loggen.loggen()

@given("the user is logged in and on the inventory page")
def user_on_inventory_page(browser):
    logger.info("Logging in and navigating to inventory page")

    login_page = LoginPage(browser)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(browser)

    Assert.assert_true(
        inventory_page.is_loaded(),
        "Inventory page should be loaded",
    )

    logger.info(f"Current URL: {browser.current_url}")
    print("Current URL:", browser.current_url)


@given(parsers.parse('"{product}" is in the cart'))
def product_in_cart(browser, product):
    logger.info(f"Ensuring {product} is in the cart")

    page = InventoryPage(browser)

    if page.get_cart_count() == 0:
        page.add_product_to_cart(product)


# --- When ---

@when(parsers.parse('the user sorts products by "{option}"'))
def sort_products(browser, option):
    logger.info(f"Sorting products by {option}")
    InventoryPage(browser).sort_products(option)

@when(parsers.parse('the user adds "{product}" to the cart'))
def add_product(browser, product):
    logger.info(f"Adding {product} to cart")
    InventoryPage(browser).add_product_to_cart(product)

@when(parsers.parse('the user removes "{product}" from the cart'))
def remove_product(browser, product):
    logger.info(f"Removing {product} from cart")
    InventoryPage(browser).remove_product_from_cart(product)

# --- Then ---

@then("the inventory page should display products")
def verify_products(browser):
    products = InventoryPage(browser).get_product_names()

    Assert.assert_true(
        len(products) > 0,
        "Inventory should display products",
    )

@then("the products should be sorted alphabetically in ascending order")
def verify_name_sort_ascending(browser):
    products = InventoryPage(browser).get_product_names()

    Assert.assert_equal_to(
        products,
        sorted(products),
        "Products should be sorted alphabetically (A-Z)"
    )

@then("the products should be sorted alphabetically in descending order")
def verify_name_sort_descending(browser):
    products = InventoryPage(browser).get_product_names()

    Assert.assert_equal_to(
        products,
        sorted(products, reverse=True),
        "Products should be sorted alphabetically (Z-A)"
    )

@then("the products should be sorted by price in ascending order")
def verify_price_sort_ascending(browser):
    prices = InventoryPage(browser).get_product_prices()

    Assert.assert_equal_to(
        prices,
        sorted(prices),
        "Products should be sorted by price (Low to High)"
    )

@then("the products should be sorted by price in descending order")
def verify_price_sort_descending(browser):
    prices = InventoryPage(browser).get_product_prices()

    Assert.assert_equal_to(
        prices,
        sorted(prices, reverse=True),
        "Products should be sorted by price (High to Low)"
    )

@then(parsers.parse('the cart badge should display "{count}"'))
def verify_cart_count(browser, count):
    cart_count = InventoryPage(browser).get_cart_count()

    Assert.assert_equal_to(
        cart_count,
        int(count),
        "Cart badge count should match"
    )

@then("the cart badge should not be displayed")
def verify_cart_badge_removed(browser):
    cart_count = InventoryPage(browser).get_cart_count()

    Assert.assert_equal_to(
        cart_count,
        0,
        "Cart badge should not be displayed"
    )

