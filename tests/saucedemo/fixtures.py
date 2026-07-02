"""Page object fixtures.

TODO: Define pytest fixtures for each page object you create.

Example pattern (from the framework):

    @pytest.fixture(scope="module")
    def inventory_page(browser):
        from tests.saucedemo.pages.inventory_page import InventoryPage
        return InventoryPage(browser)

You may use these fixtures in your step definitions by adding the
fixture name as a parameter to your step functions.
"""
import pytest

from tests.saucedemo.pages.inventory_page import InventoryPage
from tests.saucedemo.pages.cart_page import CartPage
from tests.saucedemo.pages.checkout_step_one_page import CheckoutStepOnePage
from tests.saucedemo.pages.checkout_step_two_page import CheckoutStepTwoPage
from tests.saucedemo.pages.checkout_complete_page import CheckoutCompletePage


@pytest.fixture(scope="module")
def inventory_page(browser):
    return InventoryPage(browser)


@pytest.fixture(scope="module")
def cart_page(browser):
    return CartPage(browser)


@pytest.fixture(scope="module")
def checkout_step_one_page(browser):
    return CheckoutStepOnePage(browser)


@pytest.fixture(scope="module")
def checkout_step_two_page(browser):
    return CheckoutStepTwoPage(browser)


@pytest.fixture(scope="module")
def checkout_complete_page(browser):
    return CheckoutCompletePage(browser)