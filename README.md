# E-commerce Automation Framework

An end-to-end automation testing framework combining UI (Selenium) and API (Requests) testing for e-commerce applications.

## Features

- **UI Automation**: Selenium WebDriver + PyTest
- **API Automation**: Python Requests library
- **Page Object Model**: Clean, maintainable test structure
- **Allure Reporting**: Beautiful test reports with screenshots
- **Combined Flow**: Real-world API + UI integration tests
- **Parallel Execution**: Run tests in parallel with pytest-xdist
- **Automatic Retry**: Failed tests can be retried automatically

## Project Structure

```
Ecommerce-Automation/
├── tests/
│   ├── ui/               # UI test cases
│   │   ├── test_login.py
│   │   └── test_cart.py
│   ├── api/              # API test cases
│   │   ├── test_products.py
│   │   └── test_users.py
│   └── test_combined_flow.py  # Combined API + UI tests
├── pages/                # Page Object Model
│   ├── login_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   └── base_page.py
├── utils/
│   ├── driver_setup.py
│   └── api_helper.py
├── reports/              # Test reports
├── test_data/            # Test data files
├── requirements.txt      # Dependencies
├── pytest.ini            # PyTest configuration
└── README.md
```

## Prerequisites

- Python 3.8+
- Chrome/Firefox browser
- ChromeDriver/GeckoDriver

## Installation

```bash
pip install -r requirements.txt
```

## Running Tests

### Run all tests
```bash
pytest
```

### Run only UI tests
```bash
pytest -m ui
```

### Run only API tests
```bash
pytest -m api
```

### Run combined flow tests
```bash
pytest -m combined
```

### Run in headless mode
```bash
pytest --headless
```

### Run with specific browser
```bash
pytest --browser=chrome
```

### Run with Allure reporting
```bash
pytest --alluredir=reports/allure
allure serve reports/allure
```

### Run tests in parallel
```bash
pytest -n auto
```

### Run specific test file
```bash
pytest tests/ui/test_login.py
```

### Run with HTML report
```bash
pytest --html=reports/report.html --self-contained-html
```

## Test Coverage

### UI Tests
- ✅ Login (valid/invalid users, locked out user)
- ✅ Add product to cart
- ✅ Remove product from cart
- ✅ Multiple products handling
- ✅ Complete checkout flow
- ✅ Cancel checkout

### API Tests
- ✅ Get all products
- ✅ Get single product
- ✅ Product categories
- ✅ Products by category
- ✅ User management
- ✅ Create user

### Combined Flow Tests
- ✅ API Product → UI Shopping → Verify
- ✅ API User → UI Order → Verify
- ✅ End-to-end complete flow

## Key Features Explained

### Page Object Model (POM)
Each page is represented as a Python class with methods for interactions, making tests maintainable and readable.

### Combined Testing
Real-world scenario: API creates/validates data, UI performs actions, results verified across both layers.

### Allure Reports
Beautiful interactive reports showing:
- Test execution status
- Step-by-step logging
- Screenshots on failure
- Test duration
- Categories and stories

## Configuration

Edit `pytest.ini` to customize:
- Test paths
- Markers
- Logging
- Test execution options

## Running Specific Test Suites

```bash
# Smoke tests
pytest -m "login or cart"

# Regression tests
pytest -m "not smoke"

# Quick sanity check
pytest -m "api" -v
```

## Dependencies

- selenium==4.16.0
- pytest==7.4.4
- requests==2.31.0
- webdriver-manager==4.0.1
- allure-pytest==2.13.2
- pytest-html==4.1.1
- pytest-xdist==3.5.0

## Resume-Ready Points

- Built end-to-end automation framework using Selenium and PyTest
- Automated UI test cases for login, cart, and checkout flows
- Developed API test suite using Python Requests
- Integrated UI and API testing for end-to-end validation
- Implemented Page Object Model (POM) for maintainability
- Generated test reports using Allure

## License

MIT License