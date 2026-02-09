# AutomationExercise.com - Automated Testing Framework

## Project Overview
This project implements a comprehensive automated testing framework for [AutomationExercise.com](https://www.automationexercise.com) using the Page Object Model (POM) design pattern. The framework is built with Python, Pytest, and Playwright, with Allure integration for detailed test reporting.

## 🎯 Assignment Requirements
This implementation fulfills the re-take assignment requirements:
1. ✅ **POM Pattern Implementation** - Python + Pytest + Playwright
2. ✅ **Automated Test Scenarios**:
   - User Registration
   - Add 2 Products to Cart
   - Verify Cart Contents
   - Complete Purchase
3. ✅ **Allure Reporting** - Comprehensive HTML reports with test execution details

## 📁 Project Structure
```
automation-testing/
├── pages/
│   ├── __init__.py
│   ├── base_page.py           # Base class for all page objects
│   ├── registration_page.py   # User registration functionality
│   ├── products_page.py       # Product browsing and cart operations
│   ├── cart_page.py           # Shopping cart verification
│   └── checkout_page.py       # Checkout and payment
├── tests/
│   ├── __init__.py
│   ├── conftest.py            # Pytest fixtures and configuration
│   └── test_complete_flow.py # Main test suite
├── requirements.txt           # Project dependencies
├── pytest.ini                 # Pytest configuration
└── README.md                  # This file
```

## 🛠️ Technology Stack
- **Python 3.8+** - Programming language
- **Playwright** - Browser automation framework
- **Pytest** - Testing framework
- **Allure** - Test reporting framework

## 📋 Prerequisites
Before running the tests, ensure you have:
- Python 3.8 or higher installed
- pip (Python package manager)
- Java Runtime Environment (for Allure reports)

## ⚙️ Installation

### Step 1: Clone the Repository
```bash
git clone <your-github-repo-url>
cd automation-testing
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Install Playwright Browsers
```bash
playwright install chromium
```

### Step 5: Install Allure (for reporting)
#### Windows (using Scoop)
```bash
scoop install allure
```

#### Mac (using Homebrew)
```bash
brew install allure
```

#### Linux
```bash
# Download and extract Allure
wget https://github.com/allure-framework/allure2/releases/download/2.24.0/allure-2.24.0.tgz
tar -zxvf allure-2.24.0.tgz
sudo mv allure-2.24.0 /opt/
echo 'export PATH="/opt/allure-2.24.0/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

## 🚀 Running Tests

### Run All Tests
```bash
pytest tests/
```

### Run Specific Test
```bash
pytest tests/test_complete_flow.py::TestCompleteFlow::test_complete_ecommerce_flow
```

### Run with Allure Reporting
```bash
# Run tests and generate Allure results
pytest tests/ --alluredir=allure-results

# Generate and open Allure report
allure serve allure-results
```

### Run in Headless Mode
```bash
# Modify conftest.py and change headless=False to headless=True
# Or run with environment variable
HEADLESS=true pytest tests/
```

## 📊 Test Reports

### Allure Report Features
The Allure report includes:
- ✅ Test execution overview
- ✅ Detailed test steps with descriptions
- ✅ Screenshots on failure
- ✅ Test execution time
- ✅ Historical trends
- ✅ Test categorization by Epic, Feature, and Story

### Viewing Reports
After running tests with `--alluredir=allure-results`:
```bash
allure serve allure-results
```
This will automatically open the report in your default browser.

## 🧪 Test Scenarios

### Complete E-commerce Flow
**Test:** `test_complete_ecommerce_flow`

**Steps:**
1. **User Registration**
   - Navigate to signup page
   - Fill registration form with unique user data
   - Verify account creation success
   
2. **Add Products to Cart**
   - Navigate to products page
   - Add first product to cart
   - Add second product to cart
   
3. **Verify Cart**
   - Navigate to cart page
   - Verify 2 items in cart
   - Check product names, quantities, and prices
   
4. **Complete Purchase**
   - Proceed to checkout
   - Fill payment details
   - Confirm order
   - Verify order success

## 🏗️ Page Object Model Architecture

### BasePage
Provides common functionality:
- Navigation
- Element interaction (click, fill, get text)
- Wait mechanisms
- Visibility checks

### RegistrationPage
Handles user registration:
- Signup form submission
- Registration form completion
- Account creation verification

### ProductsPage
Manages product operations:
- Product browsing
- Adding products to cart
- Product information retrieval

### CartPage
Shopping cart functionality:
- Cart verification
- Item count checking
- Product details retrieval
- Checkout navigation

### CheckoutPage
Payment and order completion:
- Address verification
- Payment form filling
- Order placement
- Success verification

## 🔧 Configuration

### pytest.ini
```ini
[pytest]
addopts = --alluredir=allure-results --headed
testpaths = tests
python_files = test_*.py
```

### Modifying Test Data
Test data is defined in `tests/conftest.py`:
- `user_data` fixture - User registration information
- `payment_data` fixture - Payment card details

## 📝 Key Features

### Error Handling
- Try-catch blocks in all critical operations
- Automatic screenshot capture on test failure
- Detailed error messages in Allure reports

### Test Isolation
- Each test gets fresh browser instance
- Unique email generation for each test run
- Proper cleanup after test execution

### Maintainability
- Page Object Model pattern
- Clear separation of concerns
- Reusable fixtures
- Comprehensive documentation

## 🐛 Troubleshooting

### Common Issues

**Issue:** Tests fail with "Element not found"
- **Solution:** Increase timeout in `wait_for_selector()` calls
- Check if selectors are correct

**Issue:** Browser doesn't launch
- **Solution:** Run `playwright install chromium`
- Check if Playwright is installed correctly

**Issue:** Allure report doesn't generate
- **Solution:** Ensure Java is installed
- Check if Allure is in system PATH

## 📈 Future Enhancements
- [ ] Add parallel test execution
- [ ] Implement data-driven testing
- [ ] Add API testing integration
- [ ] Cross-browser testing (Firefox, Safari)
- [ ] CI/CD pipeline integration
- [ ] Visual regression testing

## 👨‍💻 Author
**Student ID:** [Your Student ID]  
**Course:** UNIT 28: Risk Analysis and Systems Testing  
**Institution:** BTEC Higher Nationals in Digital Technologies

## 📄 License
This project is created for educational purposes as part of a BTEC assignment.

## 🔗 References
- [Playwright Documentation](https://playwright.dev/python/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Allure Framework](https://docs.qameta.io/allure/)
- [AutomationExercise.com](https://www.automationexercise.com/)

---
**Last Updated:** February 2026
