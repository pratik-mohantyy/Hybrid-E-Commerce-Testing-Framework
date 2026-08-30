import requests
from config.settings import Config

class CartAPIClient:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json, text/plain, */*",
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36"
        })

    def get_first_available_product(self) -> dict:
        """Fetches the first product object directly via API."""
        url = f"{Config.BASE_API_URL}/products"
        response = self.session.get(url, timeout=10)
        response.raise_for_status()
        products = response.json().get("data", [])
        assert len(products) > 0, "No products returned from API"
        return products[0]

    def get_first_available_product_id(self) -> str:
        """Helper to get only the product ID."""
        return self.get_first_available_product()["id"]

    def create_cart_and_add_item(self, product_id: str, quantity: int = 1) -> str:
        """Creates a backend cart and adds an item via API."""
        create_cart_url = f"{Config.BASE_API_URL}/carts"
        cart_res = self.session.post(create_cart_url, timeout=10)
        cart_res.raise_for_status()
        cart_id = cart_res.json()["id"]

        add_item_url = f"{Config.BASE_API_URL}/carts/{cart_id}"
        payload = {
            "product_id": product_id,
            "quantity": quantity
        }
        item_res = self.session.post(add_item_url, json=payload, timeout=10)
        item_res.raise_for_status()
        return cart_id