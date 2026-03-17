import pytest
import allure
from utils.api_helper import api_client


@pytest.mark.api
@pytest.mark.products
@allure.story("Products API")
@allure.feature("Product Management")
class TestProductsAPI:
    
    @allure.title("Test get all products")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_all_products(self):
        with allure.step("Get all products from API"):
            response = api_client.get("/products")
        
        with allure.step("Verify response status"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Verify products returned"):
            products = response.json()
            assert len(products) > 0, "Should return at least one product"
            assert isinstance(products, list), "Should return a list of products"
    
    @allure.title("Test get single product")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_single_product(self):
        product_id = 1
        
        with allure.step(f"Get product with ID: {product_id}"):
            response = api_client.get(f"/products/{product_id}")
        
        with allure.step("Verify response status"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Verify product data"):
            product = response.json()
            assert "id" in product, "Product should have an ID"
            assert "title" in product, "Product should have a title"
            assert "price" in product, "Product should have a price"
            assert product["id"] == product_id, f"Expected product ID {product_id}"
    
    @allure.title("Test get product categories")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_product_categories(self):
        with allure.step("Get all product categories"):
            response = api_client.get("/products/categories")
        
        with allure.step("Verify response status"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Verify categories returned"):
            categories = response.json()
            assert len(categories) > 0, "Should return at least one category"
    
    @allure.title("Test get products by category")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_products_by_category(self):
        category = "electronics"
        
        with allure.step(f"Get products in category: {category}"):
            response = api_client.get(f"/products/category/{category}")
        
        with allure.step("Verify response status"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Verify products in category"):
            products = response.json()
            assert len(products) > 0, f"Should return products in {category} category"
            for product in products:
                assert product["category"] == category, "Product should be in specified category"
    
    @allure.title("Test product limit")
    @allure.severity(allure.severity_level.MINOR)
    def test_product_limit(self):
        limit = 5
        
        with allure.step(f"Get limited products: {limit}"):
            response = api_client.get(f"/products?limit={limit}")
        
        with allure.step("Verify response status"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Verify limited results"):
            products = response.json()
            assert len(products) <= limit, f"Should return at most {limit} products"
    
    @allure.title("Test sort products")
    @allure.severity(allure.severity_level.MINOR)
    def test_sort_products(self):
        with allure.step("Get sorted products (descending)"):
            response = api_client.get("/products?sort=desc")
        
        with allure.step("Verify response status"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Verify sorted results"):
            products = response.json()
            assert len(products) > 0, "Should return sorted products"
    
    @allure.title("Test get non-existent product")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_nonexistent_product(self):
        product_id = 999
        
        with allure.step(f"Try to get product with ID: {product_id}"):
            response = api_client.get(f"/products/{product_id}")
        
        with allure.step("Verify 404 response"):
            assert response.status_code == 404, f"Expected 404, got {response.status_code}"