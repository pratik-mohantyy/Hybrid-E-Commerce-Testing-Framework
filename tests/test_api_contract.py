from api.auth_client import AuthAPIClient
from api.cart_client import CartAPIClient

def test_api_user_profile_contract(api_client: AuthAPIClient, auth_token: str):
    """Direct API Contract test verifying keys and data types without UI overhead."""
    user = api_client.get_user_profile(auth_token)
    
    # Native schema validation
    assert isinstance(user["id"], str)
    assert isinstance(user["email"], str)
    assert user["email"] == "customer@practicesoftwaretesting.com"
    assert "first_name" in user
    assert "last_name" in user

def test_api_product_catalog_contract(cart_client: CartAPIClient):
    """Direct API test verifying catalog response integrity."""
    product_id = cart_client.get_first_available_product_id()
    assert isinstance(product_id, str)
    assert len(product_id) > 0