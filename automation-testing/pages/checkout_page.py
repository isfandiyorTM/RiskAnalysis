"""
CheckoutPage: Page object for checkout and payment operations
Handles address verification, order placement, and payment
"""
from pages.base_page import BasePage
from playwright.sync_api import Page


class CheckoutPage(BasePage):
    """Page object for checkout page functionality"""
    
    # Locators
    ADDRESS_DETAILS = "#address_delivery"
    REVIEW_ORDER = "#cart_info"
    COMMENT_TEXTAREA = "textarea[name='message']"
    PLACE_ORDER_BUTTON = "a[href='/payment']"
    
    # Payment page locators
    NAME_ON_CARD = "input[data-qa='name-on-card']"
    CARD_NUMBER = "input[data-qa='card-number']"
    CVC = "input[data-qa='cvc']"
    EXPIRY_MONTH = "input[data-qa='expiry-month']"
    EXPIRY_YEAR = "input[data-qa='expiry-year']"
    PAY_BUTTON = "button[data-qa='pay-button']"
    
    # Success message
    ORDER_PLACED = "h2[data-qa='order-placed']"
    SUCCESS_MESSAGE = ".col-sm-9.col-sm-offset-1 p"
    CONTINUE_BUTTON = "a[data-qa='continue-button']"
    
    def __init__(self, page: Page):
        """Initialize CheckoutPage"""
        super().__init__(page)
    
    def add_comment(self, comment: str):
        """
        Add comment/message about order
        
        Args:
            comment: Comment text
        """
        self.fill_input(self.COMMENT_TEXTAREA, comment)
    
    def place_order(self):
        """Click place order button to proceed to payment"""
        self.click_element(self.PLACE_ORDER_BUTTON)
    
    def fill_payment_details(self, payment_data: dict):
        """
        Fill payment form with card details
        
        Args:
            payment_data: Dictionary containing payment information
        """
        self.wait_for_selector(self.NAME_ON_CARD, timeout=10000)
        
        self.fill_input(self.NAME_ON_CARD, payment_data['name_on_card'])
        self.fill_input(self.CARD_NUMBER, payment_data['card_number'])
        self.fill_input(self.CVC, payment_data['cvc'])
        self.fill_input(self.EXPIRY_MONTH, payment_data['expiry_month'])
        self.fill_input(self.EXPIRY_YEAR, payment_data['expiry_year'])
    
    def confirm_payment(self):
        """Click pay and confirm order button"""
        self.click_element(self.PAY_BUTTON)
    
    def is_order_placed(self) -> bool:
        """
        Check if order was placed successfully
        
        Returns:
            True if order placed message is visible
        """
        self.wait_for_selector(self.ORDER_PLACED, timeout=10000)
        return self.is_visible(self.ORDER_PLACED)
    
    def get_success_message(self) -> str:
        """
        Get success message text
        
        Returns:
            Success message
        """
        return self.get_text(self.SUCCESS_MESSAGE)
    
    def continue_after_order(self):
        """Click continue button after successful order"""
        self.click_element(self.CONTINUE_BUTTON)
    
    def complete_purchase(self, payment_data: dict, comment: str = ""):
        """
        Complete the entire purchase process
        
        Args:
            payment_data: Payment information dictionary
            comment: Optional comment for the order
        """
        if comment:
            self.add_comment(comment)
        
        self.place_order()
        self.fill_payment_details(payment_data)
        self.confirm_payment()
