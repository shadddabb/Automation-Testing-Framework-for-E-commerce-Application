import pytest
import allure
from pages.login_page import LoginPage
from pages.base_page import InventoryPage


VALID_USERS = [
    {"username": "standard_user", "password": "secret_sauce"},
    {"username": "problem_user", "password": "secret_sauce"},
    {"username": "performance_glitch_user", "password": "secret_sauce"},
]

INVALID_USERS = [
    {"username": "invalid_user", "password": "secret_sauce"},
    {"username": "standard_user", "password": "wrong_password"},
    {"username": "", "password": "secret_sauce"},
    {"username": "standard_user", "password": ""},
    {"username": "", "password": ""},
]


@pytest.mark.ui
@pytest.mark.login
@allure.story("Login Feature")
@allure.feature("Authentication")
class TestLogin:
    
    @pytest.mark.parametrize("user", VALID_USERS)
    @allure.title("Test valid login with different users")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_valid_login(self, driver, user):
        with allure.step("Navigate to login page"):
            login_page = LoginPage(driver).load()
        
        with allure.step(f"Login with user: {user['username']}"):
            login_page.login(user["username"], user["password"])
        
        with allure.step("Verify login successful"):
            assert "inventory" in driver.current_url, f"Expected to be on inventory page, but got: {driver.current_url}"
        
        with allure.step("Logout"):
            inventory = InventoryPage(driver)
            inventory.logout()
    
    @pytest.mark.parametrize("user", INVALID_USERS)
    @allure.title("Test invalid login scenarios")
    @allure.severity(allure.severity_level.NORMAL)
    def test_invalid_login(self, driver, user):
        with allure.step("Navigate to login page"):
            login_page = LoginPage(driver).load()
        
        with allure.step(f"Attempt login with invalid credentials"):
            login_page.login(user["username"], user["password"])
        
        with allure.step("Verify login failed"):
            assert "inventory" not in driver.current_url, "Should not be logged in with invalid credentials"
            assert login_page.is_on_login_page(), "Should remain on login page"
    
    @allure.title("Test login page elements")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_page_elements(self, driver):
        with allure.step("Navigate to login page"):
            login_page = LoginPage(driver).load()
        
        with allure.step("Verify login page elements are present"):
            assert login_page.is_on_login_page(), "Should be on login page"
        
        with allure.step("Verify can enter username"):
            login_page.enter_username("test_user")
        
        with allure.step("Verify can enter password"):
            login_page.enter_password("test_pass")
    
    @allure.title("Test locked out user")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_locked_out_user(self, driver):
        with allure.step("Navigate to login page"):
            login_page = LoginPage(driver).load()
        
        with allure.step("Attempt login with locked out user"):
            login_page.login("locked_out_user", "secret_sauce")
        
        with allure.step("Verify error message displayed"):
            error_msg = login_page.get_error_message()
            assert "locked out" in error_msg.lower(), f"Expected locked out error, got: {error_msg}"