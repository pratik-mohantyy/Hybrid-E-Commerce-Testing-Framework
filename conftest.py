import pytest
from playwright.sync_api import Browser, BrowserContext, Page
from api.auth_client import AuthAPIClient
from api.cart_client import CartAPIClient
from config.settings import Config

@pytest.fixture(scope="session")
def api_client():
    return AuthAPIClient()

@pytest.fixture(scope="session")
def cart_client():
    return CartAPIClient()

@pytest.fixture(scope="session")
def auth_token(api_client):
    return api_client.login_and_get_token()

@pytest.fixture
def authenticated_page(browser: Browser, auth_token: str) -> Page:
    # Set realistic desktop headers to avoid Cloudflare bot challenges on CI runners
    context: BrowserContext = browser.new_context(
        user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36",
        viewport={"width": 1280, "height": 720},
        locale="en-US"
    )
    
    # 1. Inject token before page scripts execute
    context.add_init_script(f"""
        window.localStorage.setItem('auth-token', '{auth_token}');
    """)
    
    page: Page = context.new_page()
    page.goto(f"{Config.BASE_UI_URL}/account")
    page.wait_for_load_state("networkidle", timeout=10000)
    
    yield page
    context.close()