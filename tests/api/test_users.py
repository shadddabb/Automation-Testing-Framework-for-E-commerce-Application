import pytest
import allure
from utils.api_helper import api_client


@pytest.mark.api
@pytest.mark.users
@allure.story("Users API")
@allure.feature("User Management")
class TestUsersAPI:
    
    @allure.title("Test get all users")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_all_users(self):
        with allure.step("Get all users from API"):
            response = api_client.get("/users")
        
        with allure.step("Verify response status"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Verify users returned"):
            users = response.json()
            assert len(users) > 0, "Should return at least one user"
            assert isinstance(users, list), "Should return a list of users"
    
    @allure.title("Test get single user")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_single_user(self):
        user_id = 1
        
        with allure.step(f"Get user with ID: {user_id}"):
            response = api_client.get(f"/users/{user_id}")
        
        with allure.step("Verify response status"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Verify user data"):
            user = response.json()
            assert "id" in user, "User should have an ID"
            assert "username" in user, "User should have a username"
            assert user["id"] == user_id, f"Expected user ID {user_id}"
    
    @allure.title("Test get user limit")
    @allure.severity(allure.severity_level.NORMAL)
    def test_user_limit(self):
        limit = 3
        
        with allure.step(f"Get limited users: {limit}"):
            response = api_client.get(f"/users?limit={limit}")
        
        with allure.step("Verify response status"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Verify limited results"):
            users = response.json()
            assert len(users) <= limit, f"Should return at most {limit} users"
    
    @allure.title("Test get non-existent user")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_nonexistent_user(self):
        user_id = 999
        
        with allure.step(f"Try to get user with ID: {user_id}"):
            response = api_client.get(f"/users/{user_id}")
        
        with allure.step("Verify 404 response"):
            assert response.status_code == 404, f"Expected 404, got {response.status_code}"
    
    @allure.title("Test create user")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_user(self):
        user_data = {
            "email": "test@example.com",
            "username": "testuser123",
            "password": "testpass123",
            "firstName": "Test",
            "lastName": "User",
            "phone": "+1234567890"
        }
        
        with allure.step("Create new user"):
            response = api_client.post("/users", user_data)
        
        with allure.step("Verify response status"):
            assert response.status_code in [200, 201], f"Expected 200 or 201, got {response.status_code}"
        
        with allure.step("Verify user created"):
            result = response.json()
            assert "id" in result or response.status_code == 200, "User should be created"
    
    @allure.title("Test user login")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_user_login(self):
        login_data = {
            "username": "test",
            "password": "test"
        }
        
        with allure.step("Attempt login via API"):
            response = api_client.post("/auth/login", login_data)
        
        with allure.step("Verify response status"):
            assert response.status_code in [200, 201, 401], f"Expected valid response, got {response.status_code}"