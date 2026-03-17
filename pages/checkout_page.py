from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging
import random
import string

logger = logging.getLogger(__name__)


class CheckoutPage:
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    CANCEL_BUTTON = (By.ID, "cancel")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    CHECKOUT_STEP_ONE = "checkout-step-one"
    CHECKOUT_STEP_TWO = "checkout-step-two"
    TOTAL_LABEL = (By.CLASS_NAME, "summary_total_label")
    ITEM_TOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    QTY_LABEL = (By.CLASS_NAME, "cart_quantity_label")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def enter_first_name(self, first_name):
        logger.info(f"Entering first name: {first_name}")
        self.wait.until(EC.presence_of_element_located(self.FIRST_NAME_INPUT)).send_keys(first_name)
    
    def enter_last_name(self, last_name):
        logger.info(f"Entering last name: {last_name}")
        self.wait.until(EC.presence_of_element_located(self.LAST_NAME_INPUT)).send_keys(last_name)
    
    def enter_postal_code(self, postal_code):
        logger.info(f"Entering postal code: {postal_code}")
        self.wait.until(EC.presence_of_element_located(self.POSTAL_CODE_INPUT)).send_keys(postal_code)
    
    def click_continue(self):
        logger.info("Clicking continue")
        self.wait.until(EC.element_to_be_clickable(self.CONTINUE_BUTTON)).click()
    
    def fill_checkout_info(self, first_name=None, last_name=None, postal_code=None):
        first_name = first_name or "John"
        last_name = last_name or "Doe"
        postal_code = postal_code or "12345"
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_postal_code(postal_code)
        self.click_continue()
    
    def click_finish(self):
        logger.info("Clicking finish")
        self.wait.until(EC.element_to_be_clickable(self.FINISH_BUTTON)).click()
    
    def click_cancel(self):
        logger.info("Clicking cancel")
        self.wait.until(EC.element_to_be_clickable(self.CANCEL_BUTTON)).click()
    
    def get_complete_header_text(self):
        return self.wait.until(EC.presence_of_element_located(self.COMPLETE_HEADER)).text
    
    def get_total(self):
        return self.wait.until(EC.presence_of_element_located(self.TOTAL_LABEL)).text
    
    def get_item_total(self):
        return self.wait.until(EC.presence_of_element_located(self.ITEM_TOTAL)).text
    
    def get_tax(self):
        return self.wait.until(EC.presence_of_element_located(self.TAX)).text
    
    def is_checkout_complete(self):
        return "checkout-complete" in self.driver.current_url
    
    def is_on_checkout_step_two(self):
        return self.CHECKOUT_STEP_TWO in self.driver.current_url
    
    def click_back_home(self):
        logger.info("Clicking back to products")
        self.wait.until(EC.element_to_be_clickable(self.BACK_HOME_BUTTON)).click()