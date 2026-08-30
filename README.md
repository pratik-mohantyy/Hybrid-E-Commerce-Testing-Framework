# Hybrid E-Commerce Testing Framework

A comprehensive hybrid testing framework that combines **API testing**, **UI testing**, and **contract validation** for e-commerce applications. This framework demonstrates modern testing practices by leveraging both backend APIs and Playwright for end-to-end quality assurance.

## 🎯 Project Purpose

This framework validates the **Practice Software Testing** e-commerce application by executing intelligent tests across multiple layers:
- **API Contract Tests** - Direct API validation without UI overhead
- **Hybrid Tests** - Combined API + UI testing for realistic user workflows
- **Session Injection** - Secure token-based authentication without login UI steps
- **State Seeding** - Backend data setup for deterministic UI testing

## Key Features

* **Hybrid Execution Model:** Bypasses repetitive UI setup (login, cart creation) by performing fast backend HTTP operations via `requests` and injecting auth/cart state directly into browser `localStorage`.
* **Page Object Model (POM):** Strict separation of UI element locators and actions (`pages/`) from test assertions (`tests/`).
* **Contract & Schema Testing:** Direct API validation verifying payloads and data types natively without third-party parsing overhead.
* **Network Interception:** Uses Playwright's `page.route()` to handle dynamic single-page application (Angular) state and ensure deterministic test runs.
* **CI/CD Integrated:** Automated GitHub Actions pipeline executing tests headlessly and archiving standalone HTML execution reports.


## 🔧 Problems It Solves

| Problem | Solution |
|---------|----------|
| **Slow end-to-end tests** | Fast API layer for data setup, then UI validation |
| **Flaky tests from dynamic data** | Seed backend state via API before running UI tests |
| **Testing behind authentication** | Inject auth tokens directly into browser storage |
| **API-UI synchronization issues** | Validate both layers respond with matching data |
| **Cart/checkout unpredictability** | Mock API responses for deterministic cart state |
| **Duplicate test data creation** | Reuse backend resources across test layers |

## 🛠 Technology Stack

- **Python 3.13**
- **Playwright** - Cross-browser UI automation
- **Pytest** - Test framework with fixtures and plugins
- **Requests** - HTTP API client
- **pytest-playwright** - Playwright Pytest plugin
- **pytest-html** - HTML reporting

## 📁 Project Structure

```
hybrid-ecommerce-framework/
├── api/                          # API clients layer
│   ├── auth_client.py           # Authentication API calls
│   └── cart_client.py           # Shopping cart API calls
├── pages/                        # Page Object Model
│   ├── base_page.py             # Base class with common UI interactions
│   ├── account_page.py          # Account dashboard page
│   └── checkout_page.py         # Checkout process page
├── config/
│   └── settings.py              # Configuration and environment variables
├── tests/
│   ├── test_api_contract.py     # Pure API contract tests
│   ├── test_auth_hybrid.py      # Authentication + session injection tests
│   └── test_checkout_hybrid.py  # Cart seeding + checkout UI tests
├── conftest.py                  # Pytest configuration and shared fixtures
├── pytest.ini                   # Pytest settings
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🧪 Test Categories

### 1. **API Contract Tests** (`test_api_contract.py`)
Fast, lightweight tests that validate API response contracts without launching a browser.

```python
def test_api_user_profile_contract(api_client, auth_token):
    """Validate user profile API returns correct schema and data"""
    user = api_client.get_user_profile(auth_token)
    assert isinstance(user["id"], str)
    assert user["email"] == "customer@practicesoftwaretesting.com"
```

### 2. **Hybrid Tests** (`test_auth_hybrid.py`)
Tests that combine API calls with UI verification via session injection.

```python
def test_hybrid_session_injection(authenticated_page, api_client, auth_token):
    """Inject auth token, verify UI renders user data"""
    account_page = AccountPage(authenticated_page)
    account_page.verify_authenticated_dashboard()
    
    # Cross-layer validation
    api_user_data = api_client.get_user_profile(auth_token)
    assert api_user_data["first_name"] == "Jane"
```

### 3. **State Seeding Tests** (`test_checkout_hybrid.py`)
Tests that seed cart state via API, then validate UI rendering.

```python
def test_fast_hybrid_checkout(seeded_cart_page):
    """Create cart via API, verify items appear in checkout UI"""
    checkout_page = CheckoutPage(seeded_cart_page)
    checkout_page.verify_cart_has_items()
```

## 🚀 Getting Started

### Prerequisites
- Python 3.13 or higher
- pip package manager

### Installation

1. **Clone the repository**
```bash
cd hybrid-ecommerce-framework
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Install Playwright browsers**
```bash
playwright install
```

### Configuration

Set environment variables for test credentials (optional - defaults provided):

```bash
export TEST_USER_EMAIL="customer@practicesoftwaretesting.com"
export TEST_USER_PASSWORD="welcome01"
```

These are configured in `config/settings.py`:
- `BASE_UI_URL` = https://practicesoftwaretesting.com
- `BASE_API_URL` = https://api.practicesoftwaretesting.com

## 🧪 Running Tests

### Run all tests (headless mode - fastest)
```bash
pytest
```

### Run tests with visible browser
```bash
pytest --headed
```

### Run specific test file
```bash
pytest tests/test_api_contract.py
```

### Run specific test
```bash
pytest tests/test_auth_hybrid.py::test_hybrid_session_injection
```

### Run with verbose output
```bash
pytest -v -s
```

### Run with HTML report
```bash
pytest --html=reports/report.html --self-contained-html
```

### Run specific browser
```bash
pytest --browser chromium    # Chrome/Edge
pytest --browser firefox     # Firefox
pytest --browser webkit      # Safari
```

## 🔄 Test Fixtures (conftest.py)

The framework provides pytest fixtures for reusable test components:

| Fixture | Scope | Purpose |
|---------|-------|---------|
| `api_client` | session | Provides AuthAPIClient for API calls |
| `cart_client` | session | Provides CartAPIClient for cart operations |
| `auth_token` | session | Logs in and returns bearer token |
| `authenticated_page` | function | Browser page with injected auth token |
| `seeded_cart_page` | function | Page with pre-populated cart from API |

## 🔑 Key Features

### ✅ Session Injection
Avoid slow login flows by injecting auth tokens directly:
```python
context.add_init_script(f"""
    window.localStorage.setItem('auth-token', '{auth_token}');
""")
```

### ✅ State Seeding via API
Create test data quickly on the backend:
```python
product_id = cart_client.get_first_available_product_id()
cart_id = cart_client.create_cart_and_add_item(product_id)
```

### ✅ Route Interception
Mock API responses for deterministic tests:
```python
def handle_cart_fetch(route):
    route.fulfill(status=200, body=json.dumps(cart_response_mock))

page.route("**/carts/**", handle_cart_fetch)
```

### ✅ Page Object Model
Maintainable UI selectors and interactions:
```python
class CheckoutPage(BasePage):
    def verify_cart_has_items(self):
        self.wait_for_element_visible(self.cart_row)
```

## 📊 Test Performance

| Test Type | Speed | Browser Required | Data Setup |
|-----------|-------|------------------|------------|
| API Contract | ~0.5s | ❌ No | Fast API calls |
| Hybrid (Auth) | ~3-5s | ✅ Yes | Token injection |
| Hybrid (Checkout) | ~5-8s | ✅ Yes | API cart seeding |

## 🐛 Common Issues & Solutions

### Issue: "ModuleNotFoundError: No module named 'requests'"
**Solution:** Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: "Unrecognized arguments: --html, --screenshot"
**Solution:** Ensure pytest plugins are installed
```bash
pip install pytest-html pytest-playwright
```

### Issue: Browser won't launch
**Solution:** Install Playwright browsers
```bash
playwright install
```

### Issue: Tests fail with "element not found"
**Solution:** Increase locator wait timeout in BasePage
```python
def wait_for_element_visible(self, locator, timeout=15000):  # Increase from 8000
    expect(locator).to_be_visible(timeout=timeout)
```

## 📚 Best Practices

1. **Keep API tests independent** - They should run without UI
2. **Seed data via API, not UI** - Faster and more reliable
3. **Use Page Objects** - Centralize selectors and avoid duplication
4. **Validate at multiple layers** - API contract + UI + user behavior
5. **Mock external dependencies** - Intercept and control API responses
6. **Use descriptive test names** - Clearly state what is being validated

## 🔗 Resources

- [Playwright Documentation](https://playwright.dev/python/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Practice Software Testing App](https://practicesoftwaretesting.com/)

## 📝 License

This is a training/demo project for software testing education.

## 👨‍💻 Contributing

This is a personal learning project. Feel free to fork and experiment!
