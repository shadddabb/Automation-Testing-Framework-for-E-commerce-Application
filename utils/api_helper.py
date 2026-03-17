import requests
import logging
from typing import Optional, Dict, Any
import json

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class APIClient:
    def __init__(self, base_url: str = "https://fakestoreapi.com"):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json"
        })
    
    def get(self, endpoint: str, params: Optional[Dict] = None) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        logger.info(f"GET request to: {url}")
        response = self.session.get(url, params=params)
        logger.info(f"Response status: {response.status_code}")
        return response
    
    def post(self, endpoint: str, data: Optional[Dict] = None) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        logger.info(f"POST request to: {url}")
        response = self.session.post(url, json=data)
        logger.info(f"Response status: {response.status_code}")
        return response
    
    def put(self, endpoint: str, data: Optional[Dict] = None) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        logger.info(f"PUT request to: {url}")
        response = self.session.put(url, json=data)
        logger.info(f"Response status: {response.status_code}")
        return response
    
    def delete(self, endpoint: str) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        logger.info(f"DELETE request to: {url}")
        response = self.session.delete(url)
        logger.info(f"Response status: {response.status_code}")
        return response


class SauceDemoAPI:
    def __init__(self):
        self.base_url = "https://api.demoblaze.com"
    
    def get_products(self):
        return requests.get("https://fakestoreapi.com/products")
    
    def get_product_by_id(self, product_id: int):
        return requests.get(f"https://fakestoreapi.com/products/{product_id}")
    
    def get_users(self):
        return requests.get("https://fakestoreapi.com/users")
    
    def get_user_by_id(self, user_id: int):
        return requests.get(f"https://fakestoreapi.com/users/{user_id}")
    
    def create_user(self, user_data: Dict[str, Any]):
        return requests.post("https://fakestoreapi.com/users", json=user_data)
    
    def login_user(self, username: str, password: str):
        return requests.post("https://fakestoreapi.com/auth/login", json={
            "username": username,
            "password": password
        })


api_client = APIClient()
sauce_api = SauceDemoAPI()