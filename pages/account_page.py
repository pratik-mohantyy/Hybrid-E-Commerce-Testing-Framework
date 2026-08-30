from playwright.sync_api import Page, expect
from pages.base_page import BasePage

class AccountPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # Supports both h1 and data-test heading
        self.page_heading = page.locator("h1, [data-test='page-title']").first
        self.nav_menu = page.locator("[data-test='nav-menu']")

    def verify_authenticated_dashboard(self):
        """Asserts that user lands on the protected account page."""
        self.wait_for_element_visible(self.page_heading, timeout=10000)
        expect(self.page_heading).to_contain_text("My account")