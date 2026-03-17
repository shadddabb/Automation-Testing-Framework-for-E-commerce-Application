import pytest
import logging
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def get_chrome_options(headless=False):
    options = Options()
    if headless:
        options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--start-maximized")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-popup-blocking")
    return options


def get_firefox_options(headless=False):
    options = FirefoxOptions()
    if headless:
        options.add_argument("--headless")
    options.add_argument("--width=1920")
    options.add_argument("--height=1080")
    return options


def create_driver(browser="chrome", headless=False, implicitly_wait=10):
    driver = None
    try:
        if browser.lower() == "chrome":
            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=get_chrome_options(headless))
            logger.info("Chrome driver initialized successfully")
        elif browser.lower() == "firefox":
            service = Service(GeckoDriverManager().install())
            driver = webdriver.Firefox(service=service, options=get_firefox_options(headless))
            logger.info("Firefox driver initialized successfully")
        else:
            raise ValueError(f"Unsupported browser: {browser}")
        
        driver.implicitly_wait(implicitly_wait)
        driver.set_page_load_timeout(30)
        return driver
    except Exception as e:
        logger.error(f"Failed to create driver: {e}")
        raise


@pytest.fixture(scope="function")
def driver(request):
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    
    driver = create_driver(browser=browser, headless=headless)
    
    yield driver
    
    if driver:
        driver.quit()
        logger.info("Driver quit successfully")


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser: chrome or firefox")
    parser.addoption("--headless", action="store_true", default=False, help="Run in headless mode")