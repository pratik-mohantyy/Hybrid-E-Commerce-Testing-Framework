import json
import pytest
from playwright.sync_api import Browser, BrowserContext, Page, Route
from api.cart_client import CartAPIClient
from pages.checkout_page import CheckoutPage
from config.settings import Config

@pytest.fixture
def seeded_cart_page(browser: Browser, cart_client: CartAPIClient, auth_token: str) -> Page:
    product = cart_client.get_first_available_product()
    product_id = product["id"]
    cart_id = cart_client.create_cart_and_add_item(product_id=product_id, quantity=1)

    cart_response_mock = {
        "id": cart_id,
        "additional_discount_percentage": 0,
        "lat": 0,
        "lng": 0,
        "cart_items": [
            {
                "id": "cart-item-1",
                "cart_id": cart_id,
                "product_id": product_id,
                "quantity": 1,
                "product": product
            }
        ]
    }

    # Use realistic browser context parameters
    context: BrowserContext = browser.new_context(
        user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36",
        viewport={"width": 1280, "height": 720},
        locale="en-US"
    )
    
    context.add_init_script(f"""
        window.localStorage.setItem('auth-token', '{auth_token}');
        window.localStorage.setItem('cart_id', '{cart_id}');
    """)

    page: Page = context.new_page()

    def handle_cart_fetch(route: Route):
        route.fulfill(
            status=200,
            content_type="application/json",
            body=json.dumps(cart_response_mock)
        )

    page.route("**/carts/**", handle_cart_fetch)
    page.route("**/products**", handle_cart_fetch)
    
    page.goto(f"{Config.BASE_UI_URL}/checkout")
    page.wait_for_load_state("networkidle", timeout=10000)
    
    yield page
    context.close()

def test_fast_hybrid_checkout(seeded_cart_page: Page):
    checkout_page = CheckoutPage(seeded_cart_page)
    checkout_page.verify_cart_has_items()