from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging

logger = logging.getLogger(__name__)


class CartPage:
    CART_ITEM = (By.CLASS_NAME, "cart_item")
    REMOVE_BUTTON = (By.CLASS_NAME, "cart_button")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "cart_badge")
    INVENTORY_ITEM = (By.CLASS_NAME, "inventory_item")
    ADD_TO_CART_BUTTON = (By.CLASS_NAME, "btn_inventory")
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def open_cart(self):
        logger.info("Opening cart")
        self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()
    
    def get_cart_items_count(self):
        items = self.driver.find_elements(*self.CART_ITEM)
        return len(items)
    
    def is_cart_empty(self):
        return self.get_cart_items_count() == 0
    
    def get_cart_badge_text(self):
        try:
            badge = self.wait.until(EC.presence_of_element_located(self.CART_BADGE))
            return badge.text
        except:
            return "0"
    
    def remove_first_item(self):
        logger.info("Removing first item from cart")
        self.wait.until(EC.element_to_be_clickable(self.REMOVE_BUTTON)).click()
    
    def click_continue_shopping(self):
        logger.info("Clicking continue shopping")
        self.wait.until(EC.element_to_be_clickable(self.CONTINUE_SHOPPING_BUTTON)).click()
    
    def click_checkout(self):
        logger.info("Clicking checkout")
        self.wait.until(EC.element_to_be_clickable(self.CHECKOUT_BUTTON)).click()
    
    def add_first_product_to_cart(self):
        logger.info("Adding first product to cart")
        first_item = self.wait.until(EC.presence_of_element_located(self.INVENTORY_ITEM))
        add_button = first_item.find_element(*self.ADD_TO_CART_BUTTON)
        add_button.click()
    
    def is_on_cart_page(self):
        return "cart" in self.driver.current_url
    
    def get_item_price(self):
        item = self.wait.until(EC.presence_of_element_located(self.CART_ITEM))
        price_element = item.find_element(By.CLASS_NAME, "inventory_item_price")
        return price_element.text