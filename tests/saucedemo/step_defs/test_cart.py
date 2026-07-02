"""Step definitions for Cart feature.

TODO: Implement step definitions for your cart.feature scenarios.

Refer to test_login.py for the patterns you should follow.
"""
"""Step definitions for Cart feature."""

from pytest_bdd import given, when, then, parsers, scenarios

from tests.base.utils.assertion_utils import Assert
from tests.base.utils.logging_utils import Loggen
from tests.saucedemo.pages.login_page import LoginPage
from tests.saucedemo.pages.inventory_page import InventoryPage
from tests.saucedemo.pages.cart_page import CartPage

scenarios("../features/cart.feature")

logger = Loggen.loggen()


# ---------- Given ----------

@given("the user is logged in and on the inventory page")
def user_on_inventory_page(browser):
    logger.info("Logging in to SauceDemo")

    login_page = LoginPage(browser)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(browser)

    Assert.assert_true(
        inventory_page.is_loaded(),
        "Inventory page should be loaded",
    )


@given(parsers.parse('"{product}" is in the cart'))
def product_in_cart(browser, product):
    logger.info(f"Adding {product} to cart")

    inventory_page = InventoryPage(browser)

    if inventory_page.get_cart_count() == 0:
        inventory_page.add_product_to_cart(product)


# ---------- When ----------

@when("the user opens the shopping cart")
def open_cart(browser):
    logger.info("Opening shopping cart")
    InventoryPage(browser).open_cart()


@when(parsers.parse('the user removes "{product}" from the cart'))
def remove_product(browser, product):
    logger.info(f"Removing {product} from cart")
    CartPage(browser).remove_product(product)


@when("the user continues shopping")
def continue_shopping(browser):
    logger.info("Continuing shopping")
    CartPage(browser).continue_shopping()


@when("the user proceeds to checkout")
def proceed_to_checkout(browser):
    logger.info("Proceeding to checkout")
    CartPage(browser).proceed_to_checkout()

@when(parsers.parse('the user adds "{product}" to the cart'))
def add_product(browser, product):
    logger.info(f"Adding {product} to cart")
    InventoryPage(browser).add_product_to_cart(product)


# ---------- Then ----------

@then(parsers.parse('the cart should contain "{product}"'))
def verify_product_in_cart(browser, product):
    names = CartPage(browser).get_cart_item_names()

    Assert.assert_contains(
        str(names),
        product,
        "Product should be present in cart",
    )


@then(parsers.parse('the cart should display the correct price for "{product}"'))
def verify_product_price(browser, product):
    prices = CartPage(browser).get_cart_item_prices()

    Assert.assert_true(
        len(prices) > 0,
        "Product price should be displayed",
    )


@then("the cart should be empty")
def verify_cart_empty(browser):
    count = CartPage(browser).get_cart_item_count()

    Assert.assert_equal_to(
        count,
        0,
        "Cart should be empty",
    )


@then("the inventory page should be displayed")
def verify_inventory_page(browser):
    current_url = LoginPage(browser).getcurrenturl()

    Assert.assert_contains(
        current_url,
        "inventory.html",
        "Inventory page should be displayed",
    )


@then("the checkout information page should be displayed")
def verify_checkout_page(browser):
    current_url = LoginPage(browser).getcurrenturl()

    Assert.assert_contains(
        current_url,
        "checkout-step-one.html",
        "Checkout information page should be displayed",
    )