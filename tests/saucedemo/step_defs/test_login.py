"""Step definitions for Login feature.

This is a REFERENCE IMPLEMENTATION. Study the patterns used here and
replicate them in the step definitions you build.

Patterns demonstrated:
    - ``scenarios()`` auto-collects tests from the feature file
    - Page objects are instantiated inside step functions, not at module level (SD6)
    - Logger used instead of print() (SD9)
    - Assert utility used instead of raw assert (no bare ``assert``)
    - One assertion per @then step (SD5)
    - No Selenium imports (SD1)
    - No direct browser calls like browser.get() (SD2)
    - No ``global`` keyword (SD3)
"""
from pytest_bdd import given, when, then, parsers, scenarios

from tests.base.utils.assertion_utils import Assert
from tests.base.utils.logging_utils import Loggen
from tests.saucedemo.pages.login_page import LoginPage

scenarios('../features/login.feature')

logger = Loggen.loggen()


# --- Given ---

@given("the user is on the login page")
def user_on_login_page(browser):
    logger.info("Navigating to login page")
    login_page = LoginPage(browser)
    login_page.open()
    Assert.assert_true(login_page.is_loaded(), "Login page should be loaded")


# --- When ---

@when("the user logs in with valid credentials")
def login_with_valid_credentials(browser):
    logger.info("Logging in with standard_user")
    LoginPage(browser).login("standard_user", "secret_sauce")


@when("the user logs in as a locked-out user")
def login_as_locked_out_user(browser):
    logger.info("Logging in with locked_out_user")
    LoginPage(browser).login("locked_out_user", "secret_sauce")


@when(parsers.parse('the user logs in with "{username}" and "{password}"'))
def login_with_credentials(browser, username, password):
    logger.info(f"Logging in with username='{username}'")
    LoginPage(browser).login(username, password)


@when("the user submits login without a username")
def login_without_username(browser):
    logger.info("Submitting login without username")
    LoginPage(browser).login("", "secret_sauce")


@when("the user submits login without a password")
def login_without_password(browser):
    logger.info("Submitting login without password")
    LoginPage(browser).login("standard_user", "")


# --- Then ---

@then("the inventory page should be displayed")
def verify_inventory_page_displayed(browser):
    logger.info("Verifying redirect to inventory page")
    current_url = LoginPage(browser).getcurrenturl()
    Assert.assert_contains(
        current_url,
        "inventory.html",
        "Should be redirected to the inventory page",
    )


@then("an error message should indicate the user is locked out")
def verify_locked_out_error(browser):
    logger.info("Verifying locked-out error message")
    error_msg = LoginPage(browser).get_error_message()
    Assert.assert_contains(
        error_msg,
        "locked out",
        "Error should mention the user is locked out",
    )


@then(parsers.parse('the error message should contain "{expected_error}"'))
def verify_error_message_contains(browser, expected_error):
    logger.info(f"Verifying error message contains: {expected_error}")
    error_msg = LoginPage(browser).get_error_message()
    Assert.assert_contains(
        error_msg,
        expected_error,
        f"Error message should contain '{expected_error}'",
    )
