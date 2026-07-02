"""Login Page object for the SauceDemo application.

This is a REFERENCE IMPLEMENTATION. Study the patterns used here and
replicate them in the page objects you build.

Patterns demonstrated:
    - Locators are module-level private dict ``_locators`` (P3)
    - ``By`` import is used ONLY for locator tuple definitions
    - No Selenium execution APIs (WebDriverWait, EC, ActionChains) (P2)
    - No assertions (P1) — methods return values for step defs to assert
    - No test data awareness (P9) — credentials received as parameters
    - ``is_loaded()`` readiness check (P6)
    - Methods represent user intent (P4): ``login()``, not ``click_login_button()``
    - State queries return typed values (P8): ``get_error_message() -> str``
    - Uses ``self.method()`` not ``BasePage.method(self)`` (P12)
"""
from selenium.webdriver.common.by import By

from tests.base.web_actions import BasePage

_locators = {
    "username_field": (By.ID, "user-name"),
    "password_field": (By.ID, "password"),
    "login_button": (By.ID, "login-button"),
    "error_message": (By.CSS_SELECTOR, "[data-test='error']"),
    "error_close_button": (By.CSS_SELECTOR, ".error-button"),
}


class LoginPage(BasePage):
    """Page object for the SauceDemo login page."""

    def __init__(self, browser):
        super().__init__(browser)

    # --- Readiness check (P6) ---
    def is_loaded(self) -> bool:
        """Check if the login page is fully loaded."""
        return self.is_element_visible(_locators["login_button"])

    # --- User-intent methods (P4) ---
    def open(self) -> None:
        """Navigate to the SauceDemo login page."""
        self.launch_url("https://www.saucedemo.com/")

    def login(self, username: str, password: str) -> None:
        """Log in with the given credentials.

        Pass an empty string to leave a field blank (to test validation).
        """
        if username:
            self.send_keys(_locators["username_field"], username, "Username")
        if password:
            self.send_keys(_locators["password_field"], password, "Password")
        self.click(_locators["login_button"], "Login button")

    def dismiss_error(self) -> None:
        """Dismiss the error message banner."""
        self.click(_locators["error_close_button"], "Error dismiss button")

    # --- State queries returning typed values (P8) ---
    def get_error_message(self) -> str:
        """Return the login error message text."""
        return self.get_text(_locators["error_message"], "Error message")

    def is_error_displayed(self) -> bool:
        """Check whether an error message is currently visible."""
        return self.is_element_visible(_locators["error_message"])
