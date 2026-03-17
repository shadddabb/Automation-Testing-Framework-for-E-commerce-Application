from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging

logger = logging.getLogger(__name__)


class LoginPage:
    URL = "https://www.saucedemo.com/"
    
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CLASS_NAME, "error-message-container")
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def load(self):
        logger.info(f"Loading page: {self.URL}")
        self.driver.get(self.URL)
        return self
    
    def enter_username(self, username):
        logger.info(f"Entering username: {username}")
        self.wait.until(EC.presence_of_element_located(self.USERNAME_INPUT)).send_keys(username)
    
    def enter_password(self, password):
        logger.info(f"Entering password")
        self.wait.until(EC.presence_of_element_located(self.PASSWORD_INPUT)).send_keys(password)
    
    def click_login(self):
        logger.info("Clicking login button")
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()
    
    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
    
    def get_error_message(self):
        return self.wait.until(EC.presence_of_element_located(self.ERROR_MESSAGE)).text
    
    def is_login_successful(self):
        return "inventory" in self.driver.current_url
    
    def is_on_login_page(self):
        return "saucedemo.com" in self.driver.current_url and "inventory" not in self.driver.current_url