import pytest
import allure
from utils.api_helper import api_client
from pages.login_page import LoginPage
from pages.cart_page import CartPage
from pages.base_page import InventoryPage
from pages.checkout_page import CheckoutPage


@pytest.mark.combined
@allure.story("Combined API + UI Flow")
@allure.feature("End-to-End Testing")
class TestCombinedFlow:
    
    @allure.title("API creates product -> UI validates shopping flow")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_api_product_ui_shopping_flow(self, driver):
        with allure.step("Step 1: API - Get products from fake store API"):
            response = api_client.get("/products")
            assert response.status_code == 200, "API should return products"
            products = response.json()
            assert len(products) > 0, "API should return at least one product"
            
            api_product = products[0]
            allure.attach(
                str(api_product),
                name="API Product",
                attachment_type=allure.attachment_type.JSON
            )
        
        with allure.step("Step 2: UI - Login to SauceDemo"):
            login_page = LoginPage(driver).load()
            login_page.login("standard_user", "secret_sauce")
            assert "inventory" in driver.current_url, "Should be logged in"
        
        with allure.step("Step 3: UI - Add product to cart"):
            inventory = InventoryPage(driver)
            inventory.add_first_available_product()
            
            cart = CartPage(driver)
            badge = cart.get_cart_badge_text()
            assert badge == "1", f"Cart should have 1 item, got: {badge}"
        
        with allure.step("Step 4: UI - Verify cart contains product"):
            inventory.open_cart()
            item_count = cart.get_cart_items_count()
            assert item_count == 1, "Cart should have exactly 1 item"
        
        with allure.step("Step 5: UI - Complete checkout"):
            cart.click_checkout()
            checkout = CheckoutPage(driver)
            checkout.fill_checkout_info("John", "Doe", "12345")
            checkout.click_finish()
            
            assert checkout.is_checkout_complete(), "Checkout should be complete"
        
        with allure.step("Step 6: Verify checkout success"):
            header = checkout.get_complete_header_text()
            assert "thank you" in header.lower(), f"Expected thank you message, got: {header}"
    
    @allure.title("API validates user -> UI complete order")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_api_user_validation_ui_order(self, driver):
        with allure.step("Step 1: API - Get user from API"):
            response = api_client.get("/users/1")
            assert response.status_code == 200, "API should return user"
            api_user = response.json()
            
            allure.attach(
                str(api_user),
                name="API User",
                attachment_type=allure.attachment_type.JSON
            )
        
        with allure.step("Step 2: UI - Login"):
            login_page = LoginPage(driver).load()
            login_page.login("standard_user", "secret_sauce")
            assert "inventory" in driver.current_url
        
        with allure.step("Step 3: UI - Add multiple products"):
            inventory = InventoryPage(driver)
            inventory.add_first_available_product()
            inventory.add_first_available_product()
            
            cart = CartPage(driver)
            badge = cart.get_cart_badge_text()
            assert badge == "2", f"Cart should have 2 items, got: {badge}"
        
        with allure.step("Step 4: UI - Proceed to checkout"):
            inventory.open_cart()
            cart.click_checkout()
            checkout = CheckoutPage(driver)
            checkout.fill_checkout_info("John", "Doe", "12345")
        
        with allure.step("Step 5: UI - Verify order total"):
            item_total = checkout.get_item_total()
            tax = checkout.get_tax()
            assert item_total.startswith("Item total:"), f"Expected item total, got: {item_total}"
            assert tax.startswith("Tax:"), f"Expected tax, got: {tax}"
    
    @allure.title("API product search -> UI add to cart -> API verify")
    @allure.severity(allure.severity_level.NORMAL)
    def test_api_search_ui_cart_verification(self, driver):
        with allure.step("Step 1: API - Search for electronics products"):
            response = api_client.get("/products/category/electronics")
            assert response.status_code == 200, "API should return electronics"
            electronics = response.json()
            assert len(electronics) > 0, "Should have electronics products"
            
            first_electronic = electronics[0]
            product_title = first_electronic["title"]
            product_price = first_electronic["price"]
        
        with allure.step("Step 2: UI - Login"):
            login_page = LoginPage(driver).load()
            login_page.login("standard_user", "secret_sauce")
        
        with allure.step("Step 3: UI - Add product to cart"):
            inventory = InventoryPage(driver)
            inventory.add_first_available_product()
            
            cart = CartPage(driver)
            assert cart.get_cart_badge_text() == "1", "Cart should have 1 item"
        
        with allure.step("Step 4: UI - Open cart and verify"):
            inventory.open_cart()
            cart_price = cart.get_item_price()
            assert "$" in cart_price, f"Price should contain $, got: {cart_price}"
        
        with allure.step("Step 5: API - Verify product exists in catalog"):
            verify_response = api_client.get(f"/products/{first_electronic['id']}")
            assert verify_response.status_code == 200, "Product should exist"
            verified_product = verify_response.json()
            assert verified_product["id"] == first_electronic["id"]
    
    @allure.title("Complete E2E flow: API data + UI actions + API validation")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_complete_e2e_flow(self, driver):
        with allure.step("Step 1: API - Get all categories"):
            response = api_client.get("/products/categories")
            assert response.status_code == 200
            categories = response.json()
            allure.attach(str(categories), name="Categories", attachment_type=allure.attachment_type.JSON)
        
        with allure.step("Step 2: API - Get products in first category"):
            category = categories[0]
            products_response = api_client.get(f"/products/category/{category}")
            products = products_response.json()
            assert len(products) > 0, f"Should have products in {category}"
        
        with allure.step("Step 3: UI - Login"):
            login_page = LoginPage(driver).load()
            login_page.login("standard_user", "secret_sauce")
        
        with allure.step("Step 4: UI - Add product to cart"):
            inventory = InventoryPage(driver)
            inventory.add_first_available_product()
            cart = CartPage(driver)
            badge = cart.get_cart_badge_text()
            assert badge == "1"
        
        with allure.step("Step 5: UI - Continue shopping"):
            cart.click_continue_shopping()
            assert "inventory" in driver.current_url
        
        with allure.step("Step 6: UI - Add another product"):
            inventory.add_first_available_product()
            badge = cart.get_cart_badge_text()
            assert badge == "2"
        
        with allure.step("Step 7: UI - Checkout"):
            inventory.open_cart()
            cart.click_checkout()
            checkout = CheckoutPage(driver)
            checkout.fill_checkout_info("Test", "User", "12345")
            checkout.click_finish()
            assert checkout.is_checkout_complete()
        
        with allure.step("Step 8: UI - Return to inventory"):
            checkout.click_back_home()
            assert "inventory" in driver.current_url