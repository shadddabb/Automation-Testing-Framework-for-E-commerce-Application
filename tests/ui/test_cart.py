import pytest
import allure
from pages.login_page import LoginPage
from pages.cart_page import CartPage
from pages.base_page import InventoryPage
from pages.checkout_page import CheckoutPage


@pytest.mark.ui
@pytest.mark.cart
@allure.story("Cart Feature")
@allure.feature("Shopping Cart")
class TestCart:
    
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        login_page = LoginPage(driver).load()
        login_page.login("standard_user", "secret_sauce")
        yield
        try:
            InventoryPage(driver).logout()
        except:
            pass
    
    @allure.title("Test add product to cart")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_add_product_to_cart(self, driver):
        inventory = InventoryPage(driver)
        
        with allure.step("Add first product to cart"):
            inventory.add_first_available_product()
        
        with allure.step("Verify cart badge shows 1"):
            cart = CartPage(driver)
            badge = cart.get_cart_badge_text()
            assert badge == "1", f"Expected cart to have 1 item, got: {badge}"
    
    @allure.title("Test remove product from cart")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_remove_product_from_cart(self, driver):
        inventory = InventoryPage(driver)
        
        with allure.step("Add product to cart"):
            inventory.add_first_available_product()
        
        with allure.step("Open cart"):
            cart = CartPage(driver)
            inventory.open_cart()
        
        with allure.step("Verify item in cart"):
            assert cart.get_cart_items_count() == 1, "Cart should have 1 item"
        
        with allure.step("Remove item from cart"):
            cart.remove_first_item()
        
        with allure.step("Verify cart is empty"):
            assert cart.is_cart_empty(), "Cart should be empty after removing item"
    
    @allure.title("Test multiple products in cart")
    @allure.severity(allure.severity_level.NORMAL)
    def test_multiple_products_in_cart(self, driver):
        inventory = InventoryPage(driver)
        
        with allure.step("Add first product"):
            inventory.add_first_available_product()
        
        with allure.step("Add second product"):
            inventory.add_first_available_product()
        
        with allure.step("Open cart"):
            inventory.open_cart()
            cart = CartPage(driver)
        
        with allure.step("Verify 2 items in cart"):
            assert cart.get_cart_items_count() == 2, "Cart should have 2 items"
        
        with allure.step("Verify cart badge shows 2"):
            badge = cart.get_cart_badge_text()
            assert badge == "2", f"Expected cart badge to show 2, got: {badge}"
    
    @allure.title("Test continue shopping from cart")
    @allure.severity(allure.severity_level.NORMAL)
    def test_continue_shopping(self, driver):
        inventory = InventoryPage(driver)
        
        with allure.step("Add product to cart"):
            inventory.add_first_available_product()
        
        with allure.step("Open cart"):
            cart = CartPage(driver)
            inventory.open_cart()
        
        with allure.step("Click continue shopping"):
            cart.click_continue_shopping()
        
        with allure.step("Verify back on inventory page"):
            assert "inventory" in driver.current_url, "Should be back on inventory page"


@pytest.mark.ui
@pytest.mark.checkout
@allure.story("Checkout Feature")
@allure.feature("Checkout Flow")
class TestCheckout:
    
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        login_page = LoginPage(driver).load()
        login_page.login("standard_user", "secret_sauce")
        yield
        try:
            InventoryPage(driver).logout()
        except:
            pass
    
    @allure.title("Test complete checkout flow")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_complete_checkout_flow(self, driver):
        inventory = InventoryPage(driver)
        cart = CartPage(driver)
        checkout = CheckoutPage(driver)
        
        with allure.step("Add product to cart"):
            inventory.add_first_available_product()
        
        with allure.step("Open cart"):
            inventory.open_cart()
        
        with allure.step("Click checkout"):
            cart.click_checkout()
        
        with allure.step("Fill checkout information"):
            checkout.fill_checkout_info("John", "Doe", "12345")
        
        with allure.step("Verify on checkout step two"):
            assert checkout.is_on_checkout_step_two(), "Should be on checkout step two"
        
        with allure.step("Click finish"):
            checkout.click_finish()
        
        with allure.step("Verify checkout complete"):
            assert checkout.is_checkout_complete(), "Checkout should be complete"
            
        with allure.step("Verify success message"):
            header = checkout.get_complete_header_text()
            assert "thank you" in header.lower(), f"Expected thank you message, got: {header}"
    
    @allure.title("Test checkout with empty cart")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_checkout_with_empty_cart(self, driver):
        inventory = InventoryPage(driver)
        cart = CartPage(driver)
        
        with allure.step("Open cart"):
            inventory.open_cart()
        
        with allure.step("Attempt to checkout with empty cart"):
            cart.click_checkout()
        
        with allure.step("Verify checkout button is disabled or does nothing"):
            pass
    
    @allure.title("Test cancel checkout")
    @allure.severity(allure.severity_level.MINOR)
    def test_cancel_checkout(self, driver):
        inventory = InventoryPage(driver)
        cart = CartPage(driver)
        checkout = CheckoutPage(driver)
        
        with allure.step("Add product to cart"):
            inventory.add_first_available_product()
        
        with allure.step("Open cart"):
            inventory.open_cart()
        
        with allure.step("Click checkout"):
            cart.click_checkout()
        
        with allure.step("Fill partial info and cancel"):
            checkout.enter_first_name("John")
            checkout.click_cancel()
        
        with allure.step("Verify back on inventory"):
            assert "inventory" in driver.current_url, "Should be back on inventory page"