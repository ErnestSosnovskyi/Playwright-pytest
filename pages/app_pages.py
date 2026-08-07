import os
import time
import tempfile
import allure
import re
from playwright.sync_api import Page, expect

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.consent_banner = page.locator(".fc-consent-root .fc-cta-consent").first
        self.body = page.locator("body")

    @allure.step("Navigate to URL: {url}")
    def open(self, url: str):
        self.page.goto(url, wait_until="domcontentloaded")
        if "#google_vignette" in self.page.url:
            self.page.goto(self.page.url.split("#")[0], wait_until="domcontentloaded")

    def close_consent_banner_if_present(self):
        try:
            if self.consent_banner.is_visible(timeout=500):
                self.consent_banner.click()
        except:
            pass

    @allure.step("Scroll to the bottom of the page")
    def scroll_to_bottom(self):
        self.body.wait_for(state="attached")
        self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

    @allure.step("Scroll to the top of the page")
    def scroll_to_top(self):
        self.page.evaluate("window.scrollTo(0, 0)")


class HomePage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.home_nav_btn = page.locator("span", has_text="Home")
        self.slider_carousel = page.locator("#slider-carousel")
        self.shop_menu = page.locator(".shop-menu")
        self.subscription_header = page.locator("h2", has_text=re.compile(r"Subscription", re.IGNORECASE))
        self.subscribe_email_input = page.locator("#susbscribe_email")
        self.subscribe_button = page.locator("#subscribe")
        self.success_subscribe_msg = page.locator("#success-subscribe")
        self.scroll_up_button = page.locator("#scrollUp")
        self.full_fledged_header = page.locator("h2", has_text=re.compile(r"Full-Fledged practice website", re.IGNORECASE)).first

    @allure.step("Click Home navigation button")
    def click_home_navigation(self):
        self.home_nav_btn.click()

    @allure.step("Verify home page is visible")
    def verify_visible(self):
        expect(self.slider_carousel).to_be_visible()

    @allure.step("Click menu item: '{name}'")
    def click_menu_item(self, name: str):
        menu_item = self.shop_menu.get_by_role("link", name=name)
        menu_item.wait_for(state="visible")
        menu_item.click()
        
        if "#google_vignette" in self.page.url:
            self.page.goto(self.page.url.split("#")[0])

    @allure.step("Verify subscription section is visible")
    def verify_subscription_visible(self):
        expect(self.subscription_header).to_be_visible()

    @allure.step("Subscribe with email: '{email}'")
    def subscribe(self, email: str):
        self.subscribe_email_input.fill(email)
        self.subscribe_button.click()

    @allure.step("Verify successful subscription message")
    def verify_success_subscription(self):
        expect(self.success_subscribe_msg).to_contain_text(re.compile(r"successfully subscribed", re.IGNORECASE), timeout=20000)

    @allure.step("Click scroll up arrow button")
    def click_scroll_up_button(self):
        expect(self.scroll_up_button).to_be_visible(timeout=10000)
        self.scroll_up_button.click()

    @allure.step("Verify page is scrolled up to top header text")
    def verify_scrolled_up(self):
        expect(self.full_fledged_header).to_be_visible(timeout=15000)


class AuthPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.signup_header = page.locator("h2", has_text="New User Signup!")
        self.login_header = page.locator("h2", has_text="Login to your account")
        self.signup_name_input = page.locator("[data-qa='signup-name']")
        self.signup_email_input = page.locator("[data-qa='signup-email']")
        self.signup_button = page.locator("[data-qa='signup-button']")
        self.login_email_input = page.locator("[data-qa='login-email']")
        self.login_pwd_input = page.locator("[data-qa='login-password']")
        self.login_button = page.locator("[data-qa='login-button']")
        self.acc_info_header = page.locator("b", has_text="Enter Account Information")
        self.gender_radio = page.locator("#id_gender1")
        self.pwd_input = page.locator("[data-qa='password']")
        self.days_select = page.locator("[data-qa='days']")
        self.months_select = page.locator("[data-qa='months']")
        self.years_select = page.locator("[data-qa='years']")
        self.newsletter_check = page.locator("#newsletter")
        self.optin_check = page.locator("#optin")
        self.first_name_input = page.locator("[data-qa='first_name']")
        self.last_name_input = page.locator("[data-qa='last_name']")
        self.company_input = page.locator("[data-qa='company']")
        self.address_input = page.locator("[data-qa='address']")
        self.country_select = page.locator("[data-qa='country']")
        self.state_input = page.locator("[data-qa='state']")
        self.city_input = page.locator("[data-qa='city']")
        self.zipcode_input = page.locator("[data-qa='zipcode']")
        self.mobile_input = page.locator("[data-qa='mobile_number']")
        self.create_acc_button = page.locator("[data-qa='create-account']")

    @allure.step("Verify 'New User Signup!' header is visible")
    def verify_signup_visible(self):
        expect(self.signup_header).to_be_visible()

    @allure.step("Verify 'Login to your account' header is visible")
    def verify_login_visible(self):
        expect(self.login_header).to_be_visible()

    @allure.step("Enter name '{name}' and email '{email}' for signup")
    def signup(self, name: str, email: str):
        self.signup_name_input.fill(name)
        self.signup_email_input.fill(email)
        self.signup_button.click()

    @allure.step("Login with email '{email}' and password")
    def login(self, email: str, password: str):
        self.login_email_input.fill(email)
        self.login_pwd_input.fill(password)
        self.login_button.click()

    @allure.step("Fill account information details and submit")
    def fill_account_details(self, password: str):
        expect(self.acc_info_header).to_be_visible(timeout=15000)
        self.gender_radio.check()
        self.pwd_input.fill(password)
        self.days_select.select_option("1")
        self.months_select.select_option("1")
        self.years_select.select_option("2000")
        self.newsletter_check.check()
        self.optin_check.check()
        self.first_name_input.fill("Test")
        self.last_name_input.fill("User")
        self.company_input.fill("Test Company")
        self.address_input.fill("123 Test St")
        self.country_select.select_option("United States")
        self.state_input.fill("State")
        self.city_input.fill("City")
        self.zipcode_input.fill("12345")
        self.mobile_input.fill("1234567890")
        self.create_acc_button.click()

    @allure.step("Verify auth error message: '{message}'")
    def verify_error_message(self, message: str):
        expect(self.page.locator("p", has_text=message)).to_be_visible()


class AccountPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.account_created_header = page.locator("b", has_text="Account Created!")
        self.continue_button = page.locator("[data-qa='continue-button']")
        self.logged_in_user = page.locator("text=Logged in as").locator("b")
        self.delete_account_link = page.locator("a", has_text="Delete Account")
        self.account_deleted_header = page.locator("b", has_text="Account Deleted!")
        self.logout_link = page.locator("a", has_text="Logout")

    @allure.step("Verify account is created and click continue")
    def verify_account_created(self):
        expect(self.account_created_header).to_be_visible(timeout=20000)
        self.continue_button.click()

    @allure.step("Verify user is logged in as '{username}'")
    def verify_logged_in_as(self, username: str):
        expect(self.logged_in_user).to_have_text(username)

    @allure.step("Delete account and click continue")
    def delete_account(self):
        self.delete_account_link.click()
        expect(self.account_deleted_header).to_be_visible(timeout=20000)
        self.continue_button.click()

    @allure.step("Click logout button")
    def logout(self):
        self.logout_link.click()


class ContactUsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.get_in_touch_header = page.locator("h2", has_text=re.compile(r"Get In Touch", re.IGNORECASE))
        self.name_input = page.locator("[data-qa='name']")
        self.email_input = page.locator("[data-qa='email']")
        self.subject_input = page.locator("[data-qa='subject']")
        self.message_input = page.locator("[data-qa='message']")
        self.upload_file_input = page.locator("input[name='upload_file']")
        self.submit_button = page.locator("[data-qa='submit-button']")
        self.success_message = page.locator(".status.alert-success")

    @allure.step("Verify 'Get In Touch' header is visible")
    def verify_visible(self):
        expect(self.get_in_touch_header).to_be_visible()

    @allure.step("Fill Contact Us form with name '{name}' and email '{email}'")
    def fill_form(self, name: str, email: str, subject: str, message: str):
        self.name_input.fill(name)
        self.email_input.fill(email)
        self.subject_input.fill(subject)
        self.message_input.fill(message)

    @allure.step("Upload file, accept alert dialog, and submit form")
    def upload_file_and_submit(self):
        self.upload_file_input.set_input_files(
            {"name": "test.txt", "mimeType": "text/plain", "buffer": b"Test upload content"}
        )
        
        self.submit_button.scroll_into_view_if_needed()

        self.page.once("dialog", lambda dialog: dialog.accept())
        self.submit_button.click()

    @allure.step("Verify Contact Us success message")
    def verify_success(self):        
        expect(self.success_message).to_contain_text(
            re.compile(r"Success! Your details have been submitted successfully", re.IGNORECASE),
            timeout=15000,
        )


class ProductsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.all_products_header = page.locator("h2.title.text-center").filter(has_text=re.compile(r"All Products", re.IGNORECASE))
        self.first_product_link = page.locator(".choose a").first
        self.search_input = page.locator("#search_product")
        self.search_button = page.locator("#submit_search")
        self.searched_products_header = page.locator("h2.title.text-center", has_text=re.compile(r"SEARCHED PRODUCTS", re.IGNORECASE))
        self.product_items = page.locator(".features_items .col-sm-4")
        self.modal_close_button = page.locator("button.close-modal")
        self.recommended_cart_button = page.locator("#recommended-item-carousel .add-to-cart").first
        self.product_titles = page.locator(".productinfo p")

    @allure.step("Verify 'All Products' header is visible")
    def verify_all_products_visible(self):
        expect(self.all_products_header).to_be_visible(timeout=15000)

    @allure.step("Click 'View Product' for the first product")
    def view_first_product(self):
        self.first_product_link.scroll_into_view_if_needed()
        self.first_product_link.click()

    @allure.step("Search product by name: '{product_name}'")
    def search_product(self, product_name: str):
        self.search_input.fill(product_name)
        try:
            with self.page.expect_navigation(timeout=5000):
                self.search_button.click()
        except Exception:
            self.search_button.click()
        
        if "#google_vignette" in self.page.url:
            self.page.goto(self.page.url.split("#")[0], wait_until="domcontentloaded")
            
        expect(self.searched_products_header).to_be_visible(timeout=20000)

    @allure.step("Add first product to cart")
    def add_to_cart_first_product(self):
        first_product = self.product_items.nth(0)
        first_product.scroll_into_view_if_needed()
        first_product.hover()
        
        first_product.locator(".overlay-content .add-to-cart").click()
    
        expect(self.modal_close_button).to_be_visible(timeout=20000)
        self.modal_close_button.click()
        expect(self.modal_close_button).to_be_hidden(timeout=15000)

    @allure.step("Add second product to cart")
    def add_to_cart_second_product(self):
        second_product = self.product_items.nth(1)
        second_product.scroll_into_view_if_needed()
        second_product.hover()
        
        second_product.locator(".overlay-content .add-to-cart").click()
        
        expect(self.modal_close_button).to_be_visible(timeout=20000)
        self.modal_close_button.click()
        expect(self.modal_close_button).to_be_hidden(timeout=15000)

    @allure.step("Click category '{category}' and subcategory ID '{subcategory}'")
    def click_category(self, category: str, subcategory: str):
        category_link = self.page.locator(f"a[href='#{category}']")
        category_link.scroll_into_view_if_needed()
        category_link.click()
        
        sub_link = self.page.locator(f"a[href='/category_products/{subcategory}']")
        
        try:
            sub_link.wait_for(state="visible", timeout=3000)
        except Exception:
            category_link.click()
            sub_link.wait_for(state="visible", timeout=5000) 
        sub_link.click()

    @allure.step("Click brand: '{brand}'")
    def click_brand(self, brand: str):
        self.page.locator(f"a[href='/brand_products/{brand}']").click()

    @allure.step("Add first recommended item to cart")
    def add_recommended_to_cart(self):
        self.recommended_cart_button.scroll_into_view_if_needed()
        self.recommended_cart_button.click()
        
        expect(self.modal_close_button).to_be_visible(timeout=20000)
        self.modal_close_button.click()
        expect(self.modal_close_button).to_be_hidden(timeout=15000)

    @allure.step("Verify all the products related to search '{product_name}' are visible")
    def verify_search_results(self, product_name: str):
        expect(self.product_titles.first).to_be_visible(timeout=15000)
        
        count = self.product_titles.count()
        for i in range(count):
            expect(self.product_titles.nth(i)).to_contain_text(re.compile(product_name, re.IGNORECASE))


class ProductDetailPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.product_information = page.locator(".product-information")
        self.product_name = page.locator("h2").first
        self.product_category = page.locator("p", has_text="Category:")
        self.product_price = page.locator("span", has_text="Rs.").first
        self.product_availability = page.locator("p", has_text="Availability:")
        self.quantity_input = page.locator("#quantity")
        self.add_to_cart_button = page.locator("button.cart")
        self.modal_close_button = page.locator("button.close-modal")
        self.review_form = page.locator("#review-form")
        self.reviewer_name_input = page.locator("#name")
        self.reviewer_email_input = page.locator("#email")
        self.review_text_input = page.locator("#review")
        self.submit_review_button = page.locator("#button-review")
        self.review_success_msg = page.locator(".alert-success span")

    @allure.step("Verify product details (name, category, price, availability) are visible")
    def verify_details_visible(self):
        expect(self.product_information).to_be_visible(timeout=15000)
        expect(self.product_name).to_be_visible()
        expect(self.product_category).to_be_visible()
        expect(self.product_price).to_be_visible()
        expect(self.product_availability).to_be_visible()

    @allure.step("Set product quantity to '{qty}' and click Add to cart")
    def set_quantity_and_add(self, qty: str):
        self.quantity_input.wait_for(state="visible", timeout=10000)
        self.quantity_input.fill(qty)
        
        self.add_to_cart_button.scroll_into_view_if_needed()
        self.add_to_cart_button.click()
        
        expect(self.modal_close_button).to_be_visible(timeout=20000)
        self.modal_close_button.click()
        expect(self.modal_close_button).to_be_hidden(timeout=15000)

    @allure.step("Submit product review and verify success message")
    def submit_review(self):
        self.review_form.scroll_into_view_if_needed()
        self.reviewer_name_input.fill("Reviewer")
        self.reviewer_email_input.fill("rev@test.com")
        self.review_text_input.fill("Great product!")
        self.submit_review_button.click()
        
        expect(self.review_success_msg).to_contain_text(re.compile(r"Thank you for your review", re.IGNORECASE), timeout=20000)


class CartPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.cart_quantity_btn = page.locator(".cart_quantity button")
        self.register_login_link = page.locator("u", has_text="Register / Login")
        self.shopping_cart_active = page.locator(".active", has_text="Shopping Cart")
        self.cart_rows = page.locator("tbody tr")
        self.checkout_button = page.locator(".check_out")
        self.delete_product_button = page.locator(".cart_quantity_delete").first

    @allure.step("Verify product quantity is '{expected_qty}'")
    def verify_product_quantity(self, expected_qty: str):
        expect(self.cart_quantity_btn).to_have_text(expected_qty)

    @allure.step("Click 'Register / Login' link in cart")
    def click_register_login(self):
        self.register_login_link.click()

    @allure.step("Verify shopping cart page is displayed")
    def verify_cart_page(self):
        self.page.reload()
        expect(self.shopping_cart_active).to_be_visible()

    @allure.step("Verify cart contains exact product count: {count}")
    def verify_products_count(self, count: int):
        self.page.reload()
        expect(self.cart_rows).to_have_count(count)

    @allure.step("Click 'Proceed To Checkout' button")
    def proceed_to_checkout(self):
        expect(self.cart_rows.first).to_be_visible(timeout=15000)
        self.checkout_button.scroll_into_view_if_needed()
        self.checkout_button.click()        

    @allure.step("Remove first product from cart")
    def remove_product(self):
        self.delete_product_button.click()


class CheckoutPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.address_details_header = page.locator("h2", has_text="Address Details")
        self.review_order_header = page.locator("h2", has_text="Review Your Order")
        self.comment_textarea = page.locator("textarea[name='message']")
        self.place_order_button = page.locator("a[href='/payment']")
        self.pay_button = page.locator("[data-qa='pay-button']")
        self.name_on_card_input = page.locator("[data-qa='name-on-card']")
        self.card_number_input = page.locator("[data-qa='card-number']")
        self.cvc_input = page.locator("[data-qa='cvc']")
        self.expiry_month_input = page.locator("[data-qa='expiry-month']")
        self.expiry_year_input = page.locator("[data-qa='expiry-year']")
        self.order_placed_msg = page.locator("[data-qa='order-placed']")
        self.download_invoice_link = page.locator("a", has_text="Download Invoice")
        self.continue_button = page.locator("[data-qa='continue-button']")

    @allure.step("Verify address details and order review sections are visible")
    def verify_checkout_info(self):
        expect(self.address_details_header).to_be_visible(timeout=20000)
        expect(self.review_order_header).to_be_visible()

    @allure.step("Fill comment '{comment}' and click 'Place Order'")
    def place_order(self, comment: str):
        self.comment_textarea.scroll_into_view_if_needed()
        self.comment_textarea.wait_for(state="visible")
        self.comment_textarea.fill(comment)
        
        self.place_order_button.scroll_into_view_if_needed()
        self.place_order_button.click()

    @allure.step("Fill payment details and confirm order")
    def pay_and_confirm(self):
        expect(self.pay_button).to_be_visible(timeout=20000)
        self.name_on_card_input.fill("Test Card")
        self.card_number_input.fill("411111111111")
        self.cvc_input.fill("123")
        self.expiry_month_input.fill("12")
        self.expiry_year_input.fill("2025")
        self.pay_button.click()

    @allure.step("Verify success message 'Order Placed!'")
    def verify_order_placed(self):
        expect(self.order_placed_msg).to_be_visible(timeout=25000)

    @allure.step("Download invoice file and verify download")
    def download_invoice(self):
        with self.page.expect_download() as download_info:
            self.download_invoice_link.click()
        assert download_info.value is not None
        self.continue_button.click()