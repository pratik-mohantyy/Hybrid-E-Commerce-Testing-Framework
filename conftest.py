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
    context: BrowserContext = browser.new_context()
    
    # Inject token before page scripts run
    context.add_init_script(f"""
        window.localStorage.setItem('auth-token', '{auth_token}');
    """)
    
    page: Page = context.new_page()
    # Direct route (no hash)
    page.goto(f"{Config.BASE_UI_URL}/account")
    
    yield page
    context.close()