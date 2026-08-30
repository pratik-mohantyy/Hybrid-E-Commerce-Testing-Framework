import os

class Config:
    BASE_UI_URL = "https://practicesoftwaretesting.com"
    BASE_API_URL = "https://api.practicesoftwaretesting.com"
    
    USER_EMAIL = os.getenv("TEST_USER_EMAIL", "customer@practicesoftwaretesting.com")
    USER_PASSWORD = os.getenv("TEST_USER_PASSWORD", "welcome01")