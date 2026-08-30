from playwright.sync_api import Page, Locator, expect

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate_to(self, url: str):
        """Navigates to a specific URL."""
        self.page.goto(url)

    def wait_for_element_visible(self, locator: Locator, timeout: int = 8000):
        """Explicitly waits for an element to become visible."""
        expect(locator).to_be_visible(timeout=timeout)

    def click_element(self, locator: Locator):
        """Waits and clicks an element."""
        self.wait_for_element_visible(locator)
        locator.click()

    def fill_input(self, locator: Locator, text: str):
        """Clears and fills input text."""
        self.wait_for_element_visible(locator)
        locator.fill(text)

    def get_input_value(self, locator: Locator) -> str:
        """Retrieves current input value."""
        self.wait_for_element_visible(locator)
        return locator.input_value()

    def get_element_text(self, locator: Locator) -> str:
        """Retrieves inner text of an element."""
        self.wait_for_element_visible(locator)
        return locator.inner_text()