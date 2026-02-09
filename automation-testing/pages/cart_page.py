"""
CartPage: Page object for shopping cart operations
Handles cart viewing, verification, and checkout
"""
from pages.base_page import BasePage
from playwright.sync_api import Page


class CartPage(BasePage):
    """Page object for cart page functionality"""
    
    # Locators
    CART_INFO = "#cart_info_table"
    CART_ITEMS = "tbody tr"
    PRODUCT_NAME = ".cart_description h4 a"
    PRODUCT_PRICE = ".cart_price p"
    PRODUCT_QUANTITY = ".cart_quantity button"
    PRODUCT_TOTAL = ".cart_total_price"
    PROCEED_TO_CHECKOUT = ".btn-default.check_out"
    DELETE_PRODUCT = ".cart_quantity_delete"
    EMPTY_CART_MESSAGE = "#empty_cart"
    
    def __init__(self, page: Page):
        """Initialize CartPage"""
        super().__init__(page)
    
    def navigate_to_cart(self):
        """Navigate to cart page"""
        self.navigate_to("https://www.automationexercise.com/view_cart")
        self.wait_for_selector(self.CART_INFO, timeout=10000)
    
    def get_cart_items_count(self) -> int:
        """
        Get number of items in cart
        
        Returns:
            Number of items in cart
        """
        items = self.page.query_selector_all(self.CART_ITEMS)
        return len(items)
    
    def get_product_names(self) -> list:
        """
        Get list of all product names in cart
        
        Returns:
            List of product names
        """
        products = self.page.query_selector_all(self.PRODUCT_NAME)
        return [product.text_content().strip() for product in products]
    
    def get_product_quantity(self, product_index: int) -> int:
        """
        Get quantity of a specific product
        
        Args:
            product_index: Index of the product (0-based)
            
        Returns:
            Quantity of the product
        """
        quantities = self.page.query_selector_all(self.PRODUCT_QUANTITY)
        if product_index < len(quantities):
            return int(quantities[product_index].text_content().strip())
        return 0
    
    def get_product_price(self, product_index: int) -> str:
        """
        Get price of a specific product
        
        Args:
            product_index: Index of the product (0-based)
            
        Returns:
            Price as string
        """
        prices = self.page.query_selector_all(self.PRODUCT_PRICE)
        if product_index < len(prices):
            return prices[product_index].text_content().strip()
        return ""
    
    def get_product_total(self, product_index: int) -> str:
        """
        Get total price of a specific product
        
        Args:
            product_index: Index of the product (0-based)
            
        Returns:
            Total price as string
        """
        totals = self.page.query_selector_all(self.PRODUCT_TOTAL)
        if product_index < len(totals):
            return totals[product_index].text_content().strip()
        return ""
    
    def proceed_to_checkout(self):
        """Click proceed to checkout button"""
        self.click_element(self.PROCEED_TO_CHECKOUT)
    
    def delete_product(self, product_index: int):
        """
        Delete a product from cart
        
        Args:
            product_index: Index of the product to delete (0-based)
        """
        delete_buttons = self.page.query_selector_all(self.DELETE_PRODUCT)
        if product_index < len(delete_buttons):
            delete_buttons[product_index].click()
    
    def is_cart_empty(self) -> bool:
        """
        Check if cart is empty
        
        Returns:
            True if cart is empty
        """
        return self.get_cart_items_count() == 0
    
    def verify_product_in_cart(self, product_name: str) -> bool:
        """
        Verify if a specific product is in cart
        
        Args:
            product_name: Name of the product to verify
            
        Returns:
            True if product is in cart
        """
        product_names = self.get_product_names()
        return product_name in product_names
