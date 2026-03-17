from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import logging

logger = logging.getLogger(__name__)


class BasePage:
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    APP_LOGO = (By.CLASS_NAME, "app_logo")
    TITLE = (By.CLASS_NAME, "title")
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.actions = ActionChains(driver)
    
    def open_menu(self):
        logger.info("Opening menu")
        self.wait.until(EC.element_to_be_clickable(self.MENU_BUTTON)).click()
    
    def logout(self):
        logger.info("Logging out")
        self.open_menu()
        self.wait.until(EC.element_to_be_clickable(self.LOGOUT_LINK)).click()
    
    def get_page_title(self):
        return self.wait.until(EC.presence_of_element_located(self.TITLE)).text
    
    def get_current_url(self):
        return self.driver.current_url
    
    def is_logged_in(self):
        return "inventory" in self.driver.current_url
    
    def take_screenshot(self, filename):
        logger.info(f"Taking screenshot: {filename}")
        self.driver.save_screenshot(filename)


class InventoryPage(BasePage):
    PRODUCT_CARD = (By.CLASS_NAME, "inventory_item")
    PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICE = (By.CLASS_NAME, "inventory_item_price")
    ADD_TO_CART_BUTTON = (By.CLASS_NAME, "btn_inventory")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def get_product_count(self):
        products = self.driver.find_elements(*self.PRODUCT_CARD)
        return len(products)
    
    def get_product_names(self):
        names = self.driver.find_elements(*self.PRODUCT_NAME)
        return [name.text for name in names]
    
    def add_product_to_cart_by_name(self, product_name):
        logger.info(f"Adding product to cart: {product_name}")
        products = self.driver.find_elements(*self.PRODUCT_CARD)
        for product in products:
            name_element = product.find_element(*self.PRODUCT_NAME)
            if name_element.text == product_name:
                add_btn = product.find_element(*self.ADD_TO_CART_BUTTON)
                add_btn.click()
                return True
        return False
    
    def add_first_available_product(self):
        logger.info("Adding first available product")
        first_product = self.wait.until(EC.presence_of_element_located(self.PRODUCT_CARD))
        add_btn = first_product.find_element(*self.ADD_TO_CART_BUTTON)
        add_btn.click()
    
    def open_cart(self):
        logger.info("Opening cart from inventory")
        self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()
    
    def sort_by(self, option):
        logger.info(f"Sorting by: {option}")
        dropdown = self.wait.until(EC.element_to_be_clickable(self.SORT_DROPDOWN))
        dropdown.click()
        from selenium.webdriver.support.select import Select
        select = Select(dropdown)
        select.select_by_value(option)
    
    def is_on_inventory_page(self):
        return "inventory" in self.driver.current_url