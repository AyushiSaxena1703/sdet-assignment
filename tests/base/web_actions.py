"""BasePage — all Selenium/browser interaction lives here.

This is the WebActions layer. Page objects inherit from BasePage and use
its methods (self.click, self.send_keys, etc.) to interact with the browser.

IMPORTANT: Do NOT modify this file. It is provided as part of the framework.
"""
from contextlib import suppress

import allure
from allure_commons.types import AttachmentType
from selenium.common.exceptions import (
    ElementClickInterceptedException,
    NoSuchElementException,
    StaleElementReferenceException,
    TimeoutException,
)
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from tests.base.utils.logging_utils import Loggen
from tests.params import DEFAULT_WAIT, LONG_WAIT, SHORT_WAIT, SUPER_WAIT, ULTRA_WAIT


class BasePage:
    """Base class for all page objects. Encapsulates every browser interaction.

    Page objects inherit from this class and call ``self.click()``,
    ``self.send_keys()``, etc.  They should **never** import Selenium
    execution APIs (``WebDriverWait``, ``expected_conditions``,
    ``ActionChains``, etc.) directly.
    """

    def __init__(self, browser: WebDriver):
        self.browser: WebDriver = browser
        self.logger = Loggen.loggen()
        self._timeout: int = DEFAULT_WAIT
        self.ultra_wait = WebDriverWait(self.browser, ULTRA_WAIT)
        self.short_wait = WebDriverWait(self.browser, SHORT_WAIT)
        self.wait = WebDriverWait(self.browser, self._timeout)
        self.long_wait = WebDriverWait(self.browser, LONG_WAIT)
        self.super_wait = WebDriverWait(self.browser, SUPER_WAIT)
        self.action: ActionChains = ActionChains(self.browser)

    # ------------------------------------------------------------------
    # Timeout management
    # ------------------------------------------------------------------
    @property
    def timeout(self) -> int:
        return self._timeout

    @timeout.setter
    def timeout(self, timeout: int) -> None:
        self._timeout = timeout

    def reset_timeout(self) -> None:
        self.timeout = DEFAULT_WAIT

    # ------------------------------------------------------------------
    # Navigation
    # ------------------------------------------------------------------
    def launch_url(self, url: str) -> None:
        """Navigate the browser to the given URL."""
        self.browser.get(url)
        self.logger.info(f"Navigated to: {url}")

    def getcurrenturl(self) -> str:
        """Return the current browser URL."""
        return self.browser.current_url

    def refresh_page(self) -> None:
        """Refresh the current page."""
        self.browser.refresh()

    def go_back(self) -> None:
        """Navigate back in browser history."""
        self.browser.back()

    # ------------------------------------------------------------------
    # Click actions
    # ------------------------------------------------------------------
    def click(self, locator: tuple, name: str = 'Element') -> bool:
        """Wait for element to be clickable, then click it.

        Retries on ``ElementClickInterceptedException`` and
        ``StaleElementReferenceException``.
        """
        is_clicked = False
        for attempt in range(1, 6):
            try:
                self.long_wait.until(EC.element_to_be_clickable(locator)).click()
                is_clicked = True
                if name != 'Element':
                    self.logger.info(f"Clicked on {name}")
                break
            except ElementClickInterceptedException:
                self.screenshot_attachment(f"Click intercepted: {name}")
                self.logger.warning(
                    f"Click on {name} intercepted, retry {attempt}/5"
                )
                self._wait_seconds(2)
            except StaleElementReferenceException:
                self.logger.warning(
                    f"Stale element during click on {name}, retry {attempt}/5"
                )
                self.browser.refresh()
        return is_clicked

    def js_click(self, element: WebElement, name: str = 'Element') -> None:
        """Click an element via JavaScript."""
        for attempt in range(1, 6):
            try:
                self.browser.execute_script("arguments[0].click();", element)
                if name != 'Element':
                    self.logger.info(f"JS-clicked on {name}")
                return
            except ElementClickInterceptedException:
                self.logger.warning(
                    f"JS click intercepted on {name}, retry {attempt}/5"
                )
                self._wait_seconds(2)
            except StaleElementReferenceException:
                self.logger.warning(f"Stale element during JS click on {name}")
                self.browser.refresh()

    def double_click(self, locator: tuple, name: str = 'Element') -> None:
        """Double-click an element."""
        element = self.long_wait.until(EC.element_to_be_clickable(locator))
        ActionChains(self.browser).double_click(element).perform()
        self.logger.info(f"Double-clicked on {name}")

    def click_if_present(self, locator: tuple, timeout: int = 3) -> bool:
        """Click element if it exists; return False if not found."""
        try:
            element = WebDriverWait(self.browser, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            element.click()
            return True
        except (TimeoutException, NoSuchElementException):
            return False

    # ------------------------------------------------------------------
    # Input actions
    # ------------------------------------------------------------------
    def send_keys(self, locator: tuple, value: str, name: str = 'Element') -> None:
        """Clear a field and type a value into it."""
        for attempt in range(1, 4):
            try:
                element = self.long_wait.until(
                    EC.visibility_of_element_located(locator)
                )
                element.click()
                element.clear()
                element.send_keys(value)
                self.logger.info(f"Entered value in {name}")
                return
            except ElementClickInterceptedException:
                self.screenshot_attachment(f"Send keys intercepted: {name}")
                self._wait_seconds(2)
            except StaleElementReferenceException:
                self.logger.warning(f"Stale element during send_keys on {name}")
                self.browser.refresh()

    def clear_field(self, locator: tuple, name: str = 'Element') -> None:
        """Clear an input field."""
        element = self.long_wait.until(
            EC.visibility_of_element_located(locator)
        )
        element.clear()
        self.logger.info(f"Cleared field: {name}")

    # ------------------------------------------------------------------
    # Element retrieval
    # ------------------------------------------------------------------
    def get_text(self, locator: tuple, name: str = 'Element') -> str:
        """Return the visible text of an element."""
        element = self.long_wait.until(
            EC.visibility_of_element_located(locator)
        )
        text = element.text
        self.logger.info(f"Got text from {name}: {text}")
        return text

    def get_element_text(self, element: WebElement) -> str:
        """Return the visible text of a WebElement."""
        return element.text

    def get_attribute_value(self, locator: tuple, attribute: str) -> str | None:
        """Return an attribute value from an element found by locator."""
        element = self.long_wait.until(
            EC.visibility_of_element_located(locator)
        )
        return element.get_attribute(attribute)

    def find_element_by_visibility(self, locator: tuple) -> WebElement | None:
        """Return a visible WebElement, or None if not found within timeout."""
        with suppress(TimeoutException):
            return WebDriverWait(self.browser, self._timeout).until(
                EC.visibility_of_element_located(locator)
            )
        return None

    def find_element_by_presence(self, locator: tuple) -> WebElement | None:
        """Return a present WebElement (may be invisible), or None."""
        with suppress(TimeoutException):
            return WebDriverWait(self.browser, self._timeout).until(
                EC.presence_of_element_located(locator)
            )
        return None

    def find_all_elements_by_visibility(self, locator: tuple) -> list[WebElement] | None:
        """Return all visible WebElements matching the locator, or None."""
        with suppress(TimeoutException):
            return WebDriverWait(self.browser, self._timeout).until(
                EC.visibility_of_all_elements_located(locator)
            )
        return None

    def find_all_elements_by_presence(self, locator: tuple) -> list[WebElement] | None:
        """Return all present WebElements matching the locator, or None."""
        with suppress(TimeoutException):
            return self.wait.until(
                EC.presence_of_all_elements_located(locator)
            )
        return None

    # ------------------------------------------------------------------
    # Element state checks
    # ------------------------------------------------------------------
    def verify_locator_element(self, locator: tuple) -> bool:
        """Return True if the element is present and displayed."""
        try:
            element = self.ultra_wait.until(
                EC.presence_of_element_located(locator)
            )
            return element.is_displayed()
        except (TimeoutException, NoSuchElementException, StaleElementReferenceException):
            return False

    def is_element_visible(self, locator: tuple, timeout: int = 5) -> bool:
        """Return True if element becomes visible within timeout."""
        try:
            WebDriverWait(self.browser, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except (TimeoutException, NoSuchElementException):
            return False

    def is_element_present(self, locator: tuple, timeout: int = 2) -> bool:
        """Return True if element is present in the DOM within timeout."""
        try:
            WebDriverWait(self.browser, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except (TimeoutException, NoSuchElementException):
            return False

    # ------------------------------------------------------------------
    # Waits
    # ------------------------------------------------------------------
    def wait_for_element(self, locator: tuple, timeout: int | None = None) -> WebElement:
        """Explicitly wait for an element to be visible and return it."""
        wait = WebDriverWait(self.browser, timeout or self._timeout)
        return wait.until(EC.visibility_of_element_located(locator))

    def wait_for_element_disappear(self, locator: tuple) -> bool:
        """Wait until element becomes invisible."""
        try:
            self.long_wait.until(EC.invisibility_of_element_located(locator))
            return True
        except (TimeoutException, NoSuchElementException):
            return False

    def _wait_seconds(self, seconds: int) -> None:
        """Internal-only wait used by retry logic. NOT for page objects."""
        import time
        time.sleep(seconds)

    # ------------------------------------------------------------------
    # Scrolling
    # ------------------------------------------------------------------
    def scroll_to_view(self, locator: tuple) -> None:
        """Scroll an element into the viewport."""
        element = self.short_wait.until(
            EC.visibility_of_element_located(locator)
        )
        self.browser.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )

    def scroll_to_top(self) -> None:
        """Scroll to the top of the page."""
        self.browser.execute_script("window.scrollTo(0, 0);")

    # ------------------------------------------------------------------
    # Dropdown
    # ------------------------------------------------------------------
    def select_option_by_text(self, locator: tuple, text: str, name: str = 'Element') -> None:
        """Select a dropdown option by visible text."""
        element = self.long_wait.until(
            EC.visibility_of_element_located(locator)
        )
        Select(element).select_by_visible_text(text)
        self.logger.info(f"Selected '{text}' from {name}")

    def select_option_by_value(self, locator: tuple, value: str, name: str = 'Element') -> None:
        """Select a dropdown option by value attribute."""
        element = self.long_wait.until(
            EC.visibility_of_element_located(locator)
        )
        Select(element).select_by_value(value)
        self.logger.info(f"Selected value '{value}' from {name}")

    # ------------------------------------------------------------------
    # Mouse actions
    # ------------------------------------------------------------------
    def hover(self, locator: tuple, name: str = 'Element') -> None:
        """Hover over an element."""
        element = self.long_wait.until(
            EC.visibility_of_element_located(locator)
        )
        ActionChains(self.browser).move_to_element(element).perform()
        self.logger.info(f"Hovered over {name}")

    # ------------------------------------------------------------------
    # Screenshots
    # ------------------------------------------------------------------
    def screenshot_attachment(self, name: str) -> None:
        """Capture a screenshot and attach it to the Allure report."""
        with suppress(Exception):
            screenshot = self.browser.get_screenshot_as_png()
            allure.attach(
                screenshot, name=name, attachment_type=AttachmentType.PNG
            )

    # ------------------------------------------------------------------
    # Cookie / storage management
    # ------------------------------------------------------------------
    def delete_all_cookies(self) -> None:
        """Delete all browser cookies."""
        self.browser.delete_all_cookies()

    def clear_all_storage(self) -> None:
        """Clear cookies, localStorage, and sessionStorage."""
        self.browser.delete_all_cookies()
        self.browser.execute_script(
            "window.localStorage.clear(); window.sessionStorage.clear();"
        )
