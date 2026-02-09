"""
RegistrationPage: Page object for user registration functionality
Handles signup and account creation
"""
from pages.base_page import BasePage
from playwright.sync_api import Page


class RegistrationPage(BasePage):
    """Page object for registration and signup functionality"""
    
    # Locators for signup form
    SIGNUP_NAME = "input[data-qa='signup-name']"
    SIGNUP_EMAIL = "input[data-qa='signup-email']"
    SIGNUP_BUTTON = "button[data-qa='signup-button']"
    
    # Locators for registration form
    GENDER_MR = "#id_gender1"
    GENDER_MRS = "#id_gender2"
    PASSWORD = "input[data-qa='password']"
    DAY_DROPDOWN = "select[data-qa='days']"
    MONTH_DROPDOWN = "select[data-qa='months']"
    YEAR_DROPDOWN = "select[data-qa='years']"
    NEWSLETTER_CHECKBOX = "#newsletter"
    OFFERS_CHECKBOX = "#optin"
    
    # Address information
    FIRST_NAME = "input[data-qa='first_name']"
    LAST_NAME = "input[data-qa='last_name']"
    COMPANY = "input[data-qa='company']"
    ADDRESS = "input[data-qa='address']"
    ADDRESS2 = "input[data-qa='address2']"
    COUNTRY = "select[data-qa='country']"
    STATE = "input[data-qa='state']"
    CITY = "input[data-qa='city']"
    ZIPCODE = "input[data-qa='zipcode']"
    MOBILE = "input[data-qa='mobile_number']"
    
    # Buttons
    CREATE_ACCOUNT = "button[data-qa='create-account']"
    CONTINUE_BUTTON = "a[data-qa='continue-button']"
    
    # Success message
    ACCOUNT_CREATED = "h2[data-qa='account-created']"
    
    def __init__(self, page: Page):
        """Initialize RegistrationPage"""
        super().__init__(page)
    
    def signup(self, name: str, email: str):
        """
        Fill signup form and submit
        
        Args:
            name: User's name
            email: User's email
        """
        self.fill_input(self.SIGNUP_NAME, name)
        self.fill_input(self.SIGNUP_EMAIL, email)
        self.click_element(self.SIGNUP_BUTTON)
    
    def complete_registration(self, user_data: dict):
        """
        Complete the registration form with user details
        
        Args:
            user_data: Dictionary containing user information
        """
        # Wait for registration form to load
        self.wait_for_selector(self.PASSWORD)
        
        # Select gender
        if user_data.get('gender', 'Mr') == 'Mr':
            self.click_element(self.GENDER_MR)
        else:
            self.click_element(self.GENDER_MRS)
        
        # Fill password
        self.fill_input(self.PASSWORD, user_data['password'])
        
        # Select date of birth
        if 'day' in user_data:
            self.page.select_option(self.DAY_DROPDOWN, user_data['day'])
        if 'month' in user_data:
            self.page.select_option(self.MONTH_DROPDOWN, user_data['month'])
        if 'year' in user_data:
            self.page.select_option(self.YEAR_DROPDOWN, user_data['year'])
        
        # Check newsletter and offers
        if user_data.get('newsletter', False):
            self.click_element(self.NEWSLETTER_CHECKBOX)
        if user_data.get('offers', False):
            self.click_element(self.OFFERS_CHECKBOX)
        
        # Fill address information
        self.fill_input(self.FIRST_NAME, user_data['first_name'])
        self.fill_input(self.LAST_NAME, user_data['last_name'])
        
        if 'company' in user_data:
            self.fill_input(self.COMPANY, user_data['company'])
        
        self.fill_input(self.ADDRESS, user_data['address'])
        
        if 'address2' in user_data:
            self.fill_input(self.ADDRESS2, user_data['address2'])
        
        self.page.select_option(self.COUNTRY, user_data['country'])
        self.fill_input(self.STATE, user_data['state'])
        self.fill_input(self.CITY, user_data['city'])
        self.fill_input(self.ZIPCODE, user_data['zipcode'])
        self.fill_input(self.MOBILE, user_data['mobile'])
        
        # Submit form
        self.click_element(self.CREATE_ACCOUNT)
    
    def is_account_created(self) -> bool:
        """
        Check if account was created successfully
        
        Returns:
            True if account created message is visible
        """
        self.wait_for_selector(self.ACCOUNT_CREATED)
        return self.is_visible(self.ACCOUNT_CREATED)
    
    def continue_after_registration(self):
        """Click continue button after successful registration"""
        self.click_element(self.CONTINUE_BUTTON)
