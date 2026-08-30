import pytest
from pages.account_page import AccountPage
from api.auth_client import AuthAPIClient

def test_hybrid_session_injection(authenticated_page, api_client: AuthAPIClient, auth_token: str):
    account_page = AccountPage(authenticated_page)
    
    # UI assertion
    account_page.verify_authenticated_dashboard()

    # API verification
    api_user_data = api_client.get_user_profile(auth_token)
    
    # Cross-layer validation
    assert api_user_data["first_name"] == "Jane"
    assert api_user_data["email"] == "customer@practicesoftwaretesting.com"