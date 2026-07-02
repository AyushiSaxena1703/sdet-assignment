

from pytest_bdd import scenarios, given, when, then, parsers

from tests.base.utils.assertion_utils import Assert
from tests.base.utils.logging_utils import Loggen

from tests.saucedemo.pages.login_page import LoginPage
from tests.saucedemo.pages.inventory_page import InventoryPage
from tests.saucedemo.pages.cart_page import CartPage
from tests.saucedemo.pages.checkout_step_one_page import CheckoutStepOnePage
from tests.saucedemo.pages.checkout_step_two_page import CheckoutStepTwoPage
from tests.saucedemo.pages.checkout_complete_page import CheckoutCompletePage

scenarios("../features/checkout.feature")

logger = Loggen.loggen()


# ---------------------------------------------------------------------------
# Given
# ---------------------------------------------------------------------------

@given("the user has a product in the cart")
def user_has_product_in_cart(browser):
    logger.info("Logging in and adding product to cart")

    login_page = LoginPage(browser)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(browser)

    Assert.assert_true(
        inventory_page.is_loaded(),
        "Inventory page should be loaded",
    )

    if inventory_page.get_cart_count() == 0:
        inventory_page.add_product_to_cart("Sauce Labs Backpack")

    inventory_page.open_cart()

@given("the user is on the checkout information page")
def user_on_checkout_information_page(browser):
    logger.info("Navigating to checkout information page")

    cart_page = CartPage(browser)

    Assert.assert_true(
        cart_page.is_loaded(),
        "Cart page should be loaded",
    )

    cart_page.proceed_to_checkout()

    checkout_page = CheckoutStepOnePage(browser)

    Assert.assert_true(
        checkout_page.is_loaded(),
        "Checkout Step One page should be loaded",
    )


# ---------------------------------------------------------------------------
# When
# ---------------------------------------------------------------------------

@when(
    parsers.re(
        r'^the user enters "(?P<first_name>.*)", "(?P<last_name>.*)", and "(?P<postal_code>.*)"$'
    )
)
def enter_checkout_information(
    browser,
    first_name,
    last_name,
    postal_code,
):
    logger.info(
        f"Checkout info: {first_name}, {last_name}, {postal_code}"
    )

    CheckoutStepOnePage(browser).enter_checkout_information(
        first_name,
        last_name,
        postal_code,
    )

@when("the user finishes the checkout")
def finish_checkout(browser):
    logger.info("Finishing checkout")

    CheckoutStepTwoPage(browser).finish_checkout()


# ---------------------------------------------------------------------------
# Then
# ---------------------------------------------------------------------------

@then(
    parsers.parse(
        'the checkout error message should contain "{expected_error}"'
    )
)
def verify_checkout_error(browser, expected_error):
    error = CheckoutStepOnePage(browser).get_error_message()

    Assert.assert_contains(
        error,
        expected_error,
        "Checkout validation message should match",
    )


@then("the checkout overview page should be displayed")
def verify_checkout_overview(browser):
    Assert.assert_true(
        CheckoutStepTwoPage(browser).is_loaded(),
        "Checkout overview page should be loaded",
    )


@then("the order summary should be displayed")
def verify_order_summary(browser):
    subtotal = CheckoutStepTwoPage(browser).get_item_total()

    Assert.assert_contains(
        subtotal,
        "Item total",
        "Order summary should display subtotal",
    )


@then("the checkout complete page should be displayed")
def verify_checkout_complete(browser):
    Assert.assert_true(
        CheckoutCompletePage(browser).is_loaded(),
        "Checkout Complete page should be loaded",
    )


@then("the success message should be displayed")
def verify_success_message(browser):
    message = CheckoutCompletePage(browser).get_complete_header()

    Assert.assert_contains(
        message,
        "Thank you",
        "Order completion message should be displayed",
    )