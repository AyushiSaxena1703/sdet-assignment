"""Pytest configuration — browser fixture, test data, and hooks.

IMPORTANT: Do NOT modify this file. It is provided as part of the framework.
"""
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

from tests.base.utils.logging_utils import Loggen

logger = Loggen.loggen()


# ---------------------------------------------------------------------------
# CLI options
# ---------------------------------------------------------------------------
def pytest_addoption(parser):
    parser.addoption(
        "--browser_type",
        action="store",
        default="chrome",
        help="Browser to run tests on (chrome, firefox, edge)",
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run browser in headless mode",
    )


# ---------------------------------------------------------------------------
# Test data helper
# ---------------------------------------------------------------------------
class TestData:
    """Simple key-value store for sharing data between steps within a session."""

    def __init__(self):
        self._store: dict = {}

    def set(self, key: str, value) -> None:
        self._store[key] = value

    def get(self, key: str, default=None):
        return self._store.get(key, default)

    def all(self) -> dict:
        return dict(self._store)


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------
@pytest.fixture(scope="session")
def test_data():
    """Session-scoped test data store for sharing values between steps."""
    return TestData()


@pytest.fixture(scope="session")
def browser(request):
    """Session-scoped Chrome browser instance.

    Automatically installs the correct ChromeDriver version via
    webdriver-manager.  Override with ``--headless`` to run without a
    visible browser window.
    """
    headless = request.config.getoption("--headless")

    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    if headless:
        chrome_options.add_argument("--headless=new")

    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.implicitly_wait(10)

    logger.info("Browser session started")
    yield driver

    logger.info("Browser session ending — quitting driver")
    driver.quit()


@pytest.fixture(autouse=True)
def reset_browser_state(browser):
    """Reset browser state before each test to ensure scenario independence.

    Clears cookies and navigates through about:blank to force a clean
    page load.  This prevents React state from persisting between tests.
    """
    browser.delete_all_cookies()
    browser.get("about:blank")
    yield


# ---------------------------------------------------------------------------
# Hooks
# ---------------------------------------------------------------------------
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Capture a screenshot on test failure and attach to Allure report."""
    import allure
    from allure_commons.types import AttachmentType

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("browser")
        if driver:
            try:
                screenshot = driver.get_screenshot_as_png()
                allure.attach(
                    screenshot,
                    name=f"FAILURE: {item.name}",
                    attachment_type=AttachmentType.PNG,
                )
            except Exception:
                pass
