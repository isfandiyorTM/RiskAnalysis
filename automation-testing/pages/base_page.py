"""
BasePage: Base class for all page objects
Provides common functionality used across all pages
"""
from playwright.sync_api import Page, expect


class BasePage:
    """Base class for all page objects providing common functionality"""
    
    def __init__(self, page: Page):
        """
        Initialize BasePage with Playwright page object
        
        Args:
            page: Playwright Page object
        """
        self.page = page
    
    def navigate_to(self, url: str):
        """
        Navigate to a specific URL
        
        Args:
            url: URL to navigate to
        """
        self.page.goto(url)
    
    def click_element(self, selector: str):
        """
        Click on an element
        
        Args:
            selector: CSS selector of the element to click
        """
        self.page.click(selector)
    
    def fill_input(self, selector: str, text: str):
        """
        Fill input field with text
        
        Args:
            selector: CSS selector of the input field
            text: Text to fill in
        """
        self.page.fill(selector, text)
    
    def get_text(self, selector: str) -> str:
        """
        Get text content of an element
        
        Args:
            selector: CSS selector of the element
            
        Returns:
            Text content of the element
        """
        return self.page.text_content(selector)
    
    def is_visible(self, selector: str) -> bool:
        """
        Check if element is visible
        
        Args:
            selector: CSS selector of the element
            
        Returns:
            True if element is visible, False otherwise
        """
        return self.page.is_visible(selector)
    
    def wait_for_selector(self, selector: str, timeout: int = 30000):
        """
        Wait for element to be visible
        
        Args:
            selector: CSS selector of the element
            timeout: Maximum time to wait in milliseconds
        """
        self.page.wait_for_selector(selector, timeout=timeout)
    
    def get_current_url(self) -> str:
        """
        Get current page URL
        
        Returns:
            Current URL
        """
        return self.page.url
