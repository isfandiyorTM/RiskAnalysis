"""
ProductsPage: Page object for products browsing and cart operations
Handles product viewing and adding to cart
"""
from pages.base_page import BasePage
from playwright.sync_api import Page
import time


class ProductsPage(BasePage):
    """Page object for products page functionality"""
    
    # Locators
    PRODUCTS_LINK = "a[href='/products']"
    ALL_PRODUCTS_TITLE = ".title.text-center"
    PRODUCT_ITEM = ".single-products"
    ADD_TO_CART_BUTTON = ".product-overlay .add-to-cart"
    CONTINUE_SHOPPING = "button.btn-success"
    VIEW_CART = "a[href='/view_cart'] u"
    
    def __init__(self, page: Page):
        """Initialize ProductsPage"""
        super().__init__(page)
    
    def navigate_to_products(self):
        """Navigate to products page"""
        self.navigate_to("https://www.automationexercise.com/products")
        self.wait_for_selector(self.ALL_PRODUCTS_TITLE, timeout=10000)
    
    def add_product_to_cart_by_index(self, product_index: int):
        """
        Add product to cart by its index position
        
        Args:
            product_index: Index of the product (1-based)
        """
        # Hover over the product to make Add to Cart button visible
        product_selector = f"(//div[@class='productinfo text-center'])[{product_index}]"
        self.page.hover(product_selector)
        
        # Click Add to Cart button for this specific product
        add_to_cart_selector = f"(//div[@class='productinfo text-center'])[{product_index}]//a[@class='btn btn-default add-to-cart']"
        self.page.click(add_to_cart_selector)
        
        # Wait for modal and click Continue Shopping
        self.wait_for_selector(self.CONTINUE_SHOPPING, timeout=5000)
        self.click_element(self.CONTINUE_SHOPPING)
        time.sleep(1)  # Brief wait for modal to close
    
    def add_first_product_to_cart(self):
        """Add the first product to cart"""
        self.add_product_to_cart_by_index(1)
    
    def add_second_product_to_cart(self):
        """Add the second product to cart"""
        self.add_product_to_cart_by_index(2)
    
    def view_cart(self):
        """Navigate to cart page"""
        self.navigate_to("https://www.automationexercise.com/view_cart")
    
    def get_product_name_by_index(self, product_index: int) -> str:
        """
        Get product name by index
        
        Args:
            product_index: Index of the product (1-based)
            
        Returns:
            Product name
        """
        product_name_selector = f"(//div[@class='productinfo text-center']//p)[{product_index}]"
        return self.page.text_content(product_name_selector)
