"""
Pytest configuration and fixtures for test suite
Contains shared fixtures for browser setup and teardown
"""
import pytest
from playwright.sync_api import sync_playwright, Browser, Page, BrowserContext
import allure


@pytest.fixture(scope="function")
def browser_context():
    """
    Fixture to create and manage browser context
    Yields a browser context that is closed after test completion
    """
    with sync_playwright() as playwright:
        # Launch browser
        browser = playwright.chromium.launch(
            headless=False,
            args=['--start-maximized']
        )
        
        # Create context with viewport settings
        context = browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        )
        
        yield context
        
        # Cleanup
        context.close()
        browser.close()


@pytest.fixture(scope="function")
def page(browser_context: BrowserContext):
    """
    Fixture to create a new page for each test
    Automatically captures screenshot on test failure
    
    Args:
        browser_context: Browser context from browser_context fixture
        
    Yields:
        Page object for test execution
    """
    page = browser_context.new_page()
    
    yield page
    
    # Capture screenshot on failure
    if hasattr(pytest, 'current_test_failed') and pytest.current_test_failed:
        screenshot = page.screenshot()
        allure.attach(
            screenshot,
            name="failure_screenshot",
            attachment_type=allure.attachment_type.PNG
        )
    
    page.close()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to track test failures for screenshot capture
    """
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:
        pytest.current_test_failed = True
    else:
        pytest.current_test_failed = False


# Test data fixtures
@pytest.fixture(scope="function")
def user_data():
    """
    Fixture providing test user data
    Creates unique email for each test run
    """
    import time
    timestamp = str(int(time.time()))
    
    return {
        'name': 'Test User',
        'email': f'testuser{timestamp}@automationtest.com',
        'password': 'TestPass@123',
        'gender': 'Mr',
        'day': '15',
        'month': 'June',
        'year': '1990',
        'newsletter': True,
        'offers': True,
        'first_name': 'Test',
        'last_name': 'User',
        'company': 'Test Company',
        'address': '123 Test Street',
        'address2': 'Apartment 4B',
        'country': 'United States',
        'state': 'California',
        'city': 'Los Angeles',
        'zipcode': '90001',
        'mobile': '+1234567890'
    }


@pytest.fixture(scope="function")
def payment_data():
    """
    Fixture providing test payment data
    """
    return {
        'name_on_card': 'Test User',
        'card_number': '4532015112830366',
        'cvc': '123',
        'expiry_month': '12',
        'expiry_year': '2027'
    }
