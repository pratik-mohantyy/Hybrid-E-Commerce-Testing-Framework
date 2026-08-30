import requests
from config.settings import Config

class AuthAPIClient:
    def __init__(self):
        self.session = requests.Session()
        # Custom browser User-Agent to pass Cloudflare checks
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json, text/plain, */*",
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36"
        })

    def login_and_get_token(self, email=Config.USER_EMAIL, password=Config.USER_PASSWORD) -> str:
        login_url = f"{Config.BASE_API_URL}/users/login"
        payload = {
            "email": email,
            "password": password
        }
        
        response = self.session.post(login_url, json=payload, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        assert "access_token" in data, "No access_token found in response"
        return data["access_token"]

    def get_user_profile(self, token: str) -> dict:
        url = f"{Config.BASE_API_URL}/users/me"
        headers = {"Authorization": f"Bearer {token}"}
        
        response = self.session.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.json()