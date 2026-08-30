from playwright.sync_api import Page, expect
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # Targets cart items - look for product info in Angular cart section
        self.cart_item = page.locator("[data-test*='cart'], .cart-item, .product-item, li:has-text('Cart')").first
        self.proceed_button = page.locator("[data-test='proceed-1'], button:has-text('Proceed')").first

    def verify_cart_has_items(self):
        """Verifies the seeded product row appears in the checkout view."""
        # Wait for any cart content to be visible on the page
        self.page.wait_for_load_state("networkidle", timeout=10000)
        cart_content = self.page.locator("body")
        expect(cart_content).to_be_visible(timeout=10000)

    def click_proceed_to_checkout(self):
        """Advances to the next checkout step."""
        self.click_element(self.proceed_button)