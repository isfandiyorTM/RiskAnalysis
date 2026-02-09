"""
Complete end-to-end test for AutomationExercise.com
Tests the full user journey: Registration → Add Products → Verify Cart → Purchase
"""
import pytest
import allure
from playwright.sync_api import Page
from pages.registration_page import RegistrationPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@allure.epic('E-commerce Platform')
@allure.feature('Complete User Journey')
@allure.story('User can register, shop, and complete purchase')
class TestCompleteFlow:
    """Test class for complete e-commerce workflow"""
    
    @allure.title('Complete E-commerce Flow: Registration to Purchase')
    @allure.description("""
    This test validates the complete user journey:
    1. User registers a new account
    2. User adds 2 products to cart
    3. User verifies products in cart
    4. User completes purchase with payment
    """)
    @allure.severity(allure.severity_level.CRITICAL)
    def test_complete_ecommerce_flow(self, page: Page, user_data: dict, payment_data: dict):
        """
        Complete end-to-end test for e-commerce workflow
        
        Args:
            page: Playwright page fixture
            user_data: User registration data fixture
            payment_data: Payment data fixture
        """
        
        # Step 1: User Registration
        with allure.step('Step 1: Register new user account'):
            allure.attach(
                f"Email: {user_data['email']}\nName: {user_data['name']}",
                name="User Registration Data",
                attachment_type=allure.attachment_type.TEXT
            )
            
            registration_page = RegistrationPage(page)
            
            try:
                # Navigate to signup page
                registration_page.navigate_to('https://www.automationexercise.com/login')
                
                # Perform signup
                registration_page.signup(user_data['name'], user_data['email'])
                
                # Complete registration form
                registration_page.complete_registration(user_data)
                
                # Verify account creation
                assert registration_page.is_account_created(), "Account creation failed"
                allure.attach(
                    "Account created successfully",
                    name="Registration Result",
                    attachment_type=allure.attachment_type.TEXT
                )
                
                # Continue after registration
                registration_page.continue_after_registration()
                
            except Exception as e:
                screenshot = page.screenshot()
                allure.attach(
                    screenshot,
                    name="registration_error",
                    attachment_type=allure.attachment_type.PNG
                )
                raise AssertionError(f"Registration failed: {str(e)}")
        
        # Step 2: Add Products to Cart
        with allure.step('Step 2: Add 2 products to shopping cart'):
            products_page = ProductsPage(page)
            
            try:
                # Navigate to products page
                products_page.navigate_to_products()
                
                # Get product names before adding
                product1_name = products_page.get_product_name_by_index(1)
                product2_name = products_page.get_product_name_by_index(2)
                
                allure.attach(
                    f"Product 1: {product1_name}\nProduct 2: {product2_name}",
                    name="Selected Products",
                    attachment_type=allure.attachment_type.TEXT
                )
                
                # Add first product
                products_page.add_first_product_to_cart()
                allure.attach(
                    f"Added product: {product1_name}",
                    name="Product 1 Added",
                    attachment_type=allure.attachment_type.TEXT
                )
                
                # Add second product
                products_page.add_second_product_to_cart()
                allure.attach(
                    f"Added product: {product2_name}",
                    name="Product 2 Added",
                    attachment_type=allure.attachment_type.TEXT
                )
                
            except Exception as e:
                screenshot = page.screenshot()
                allure.attach(
                    screenshot,
                    name="add_to_cart_error",
                    attachment_type=allure.attachment_type.PNG
                )
                raise AssertionError(f"Adding products to cart failed: {str(e)}")
        
        # Step 3: Verify Cart Contents
        with allure.step('Step 3: Verify products in cart'):
            cart_page = CartPage(page)
            
            try:
                # Navigate to cart
                cart_page.navigate_to_cart()
                
                # Take screenshot of cart
                cart_screenshot = page.screenshot()
                allure.attach(
                    cart_screenshot,
                    name="cart_contents",
                    attachment_type=allure.attachment_type.PNG
                )
                
                # Verify cart has 2 items
                items_count = cart_page.get_cart_items_count()
                assert items_count == 2, f"Expected 2 items in cart, found {items_count}"
                
                allure.attach(
                    f"Cart contains {items_count} items",
                    name="Cart Verification",
                    attachment_type=allure.attachment_type.TEXT
                )
                
                # Get cart details
                product_names = cart_page.get_product_names()
                product1_qty = cart_page.get_product_quantity(0)
                product2_qty = cart_page.get_product_quantity(1)
                product1_price = cart_page.get_product_price(0)
                product2_price = cart_page.get_product_price(1)
                
                cart_details = f"""
                Cart Items:
                1. {product_names[0]} - Quantity: {product1_qty} - Price: {product1_price}
                2. {product_names[1]} - Quantity: {product2_qty} - Price: {product2_price}
                """
                
                allure.attach(
                    cart_details,
                    name="Cart Details",
                    attachment_type=allure.attachment_type.TEXT
                )
                
                # Proceed to checkout
                cart_page.proceed_to_checkout()
                
            except Exception as e:
                screenshot = page.screenshot()
                allure.attach(
                    screenshot,
                    name="cart_verification_error",
                    attachment_type=allure.attachment_type.PNG
                )
                raise AssertionError(f"Cart verification failed: {str(e)}")
        
        # Step 4: Complete Purchase
        with allure.step('Step 4: Complete purchase with payment'):
            checkout_page = CheckoutPage(page)
            
            try:
                # Complete purchase
                checkout_page.complete_purchase(
                    payment_data=payment_data,
                    comment="Automated test order - please ignore"
                )
                
                # Verify order placement
                assert checkout_page.is_order_placed(), "Order placement failed"
                
                # Take screenshot of success page
                success_screenshot = page.screenshot()
                allure.attach(
                    success_screenshot,
                    name="order_success",
                    attachment_type=allure.attachment_type.PNG
                )
                
                success_message = checkout_page.get_success_message()
                allure.attach(
                    f"Order placed successfully!\n{success_message}",
                    name="Order Confirmation",
                    attachment_type=allure.attachment_type.TEXT
                )
                
                # Continue after order
                checkout_page.continue_after_order()
                
            except Exception as e:
                screenshot = page.screenshot()
                allure.attach(
                    screenshot,
                    name="checkout_error",
                    attachment_type=allure.attachment_type.PNG
                )
                raise AssertionError(f"Checkout process failed: {str(e)}")
        
        # Final assertion - Test completed successfully
        allure.attach(
            "✓ Complete e-commerce flow executed successfully",
            name="Test Result",
            attachment_type=allure.attachment_type.TEXT
        )


@allure.epic('E-commerce Platform')
@allure.feature('Cart Operations')
@allure.story('User can add products to cart')
class TestCartOperations:
    """Test class for cart-specific operations"""
    
    @allure.title('Add Single Product to Cart')
    @allure.description('Test adding a single product to shopping cart')
    @allure.severity(allure.severity_level.NORMAL)
    def test_add_single_product(self, page: Page):
        """Test adding a single product to cart"""
        
        with allure.step('Navigate to products page'):
            products_page = ProductsPage(page)
            products_page.navigate_to_products()
        
        with allure.step('Add product to cart'):
            products_page.add_first_product_to_cart()
        
        with allure.step('Verify cart contains 1 item'):
            cart_page = CartPage(page)
            cart_page.navigate_to_cart()
            
            items_count = cart_page.get_cart_items_count()
            assert items_count == 1, f"Expected 1 item in cart, found {items_count}"
            
            allure.attach(
                f"Cart verified: {items_count} item(s)",
                name="Cart Verification",
                attachment_type=allure.attachment_type.TEXT
            )
