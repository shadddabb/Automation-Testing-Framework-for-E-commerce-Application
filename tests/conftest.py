import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import logging
import os

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def pytest_configure(config):
    config.addinivalue_line("markers", "ui: UI tests using Selenium")
    config.addinivalue_line("markers", "api: API tests using requests")
    config.addinivalue_line("markers", "combined: Combined UI + API tests")
    config.addinivalue_line("markers", "login: Login related tests")
    config.addinivalue_line("markers", "cart: Cart related tests")
    config.addinivalue_line("markers", "checkout: Checkout related tests")
    config.addinivalue_line("markers", "products: Product related tests")
    config.addinivalue_line("markers", "users: User related tests")


@pytest.fixture(scope="function")
def driver(request):
    headless = request.config.getoption("--headless")
    browser = request.config.getoption("--browser")
    
    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(10)
    driver.set_page_load_timeout(30)
    
    yield driver
    
    driver.quit()
    logger.info("Driver quit successfully")


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser to use: chrome or firefox"
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run tests in headless mode"
    )
    parser.addoption(
        "--base-url",
        action="store",
        default="https://www.saucedemo.com",
        help="Base URL for UI tests"
    )


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    
    if report.when == "call" and report.failed:
        if "driver" in item.funcargs:
            try:
                driver = item.funcargs["driver"]
                screenshot_path = f"reports/screenshots/{item.name}.png"
                os.makedirs("reports/screenshots", exist_ok=True)
                driver.save_screenshot(screenshot_path)
                allure.attach.file(
                    screenshot_path,
                    name="Screenshot on failure",
                    attachment_type=allure.attachment_type.PNG
                )
            except Exception as e:
                logger.error(f"Failed to capture screenshot: {e}")


@pytest.fixture
def base_url(request):
    return request.config.getoption("--base-url")