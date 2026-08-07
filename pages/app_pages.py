import os
import time
import tempfile
import allure
import re
from playwright.sync_api import Page, expect

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    @allure.step("Navigate to URL: {url}")
    def open(self, url: str):
        self.page.goto(url, wait_until="domcontentloaded")
        if "#google_vignette" in self.page.url:
            self.page.goto(self.page.url.split("#")[0], wait_until="domcontentloaded")

    def close_consent_banner_if_present(self):
        try:
            locator = self.page.locator(".fc-consent-root .fc-cta-consent").first
            if locator.is_visible(timeout=500):
                locator.click()
        except:
            pass

    @allure.step("Scroll to the bottom of the page")
    def scroll_to_bottom(self):
        self.page.wait_for_selector("body", state="attached")
        self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

    @allure.step("Scroll to the top of the page")
    def scroll_to_top(self):
        self.page.evaluate("window.scrollTo(0, 0)")

class HomePage(BasePage):
    @allure.step("Verify home page is visible")
    def verify_visible(self):
        expect(self.page.locator("#slider-carousel")).to_be_visible()

    @allure.step("Click menu item: '{name}'")
    def click_menu_item(self, name: str):
        menu_item = self.page.locator(".shop-menu").get_by_role("link", name=name)
        menu_item.wait_for(state="visible")
        menu_item.click()
        
        if "#google_vignette" in self.page.url:
            self.page.goto(self.page.url.split("#")[0])

    @allure.step("Verify subscription section is visible")
    def verify_subscription_visible(self):
        expect(self.page.locator("h2", has_text=re.compile(r"Subscription", re.IGNORECASE))).to_be_visible()

    @allure.step("Subscribe with email: '{email}'")
    def subscribe(self, email: str):
        self.page.locator("#susbscribe_email").fill(email)
        self.page.locator("#subscribe").click()

    @allure.step("Verify successful subscription message")
    def verify_success_subscription(self):
        status_locator = self.page.locator("#success-subscribe")
        expect(status_locator).to_contain_text(re.compile(r"successfully subscribed", re.IGNORECASE), timeout=20000)

    @allure.step("Click scroll up arrow button")
    def click_scroll_up_button(self):
        scroll_btn = self.page.locator("#scrollUp")
        expect(scroll_btn).to_be_visible(timeout=10000)
        scroll_btn.click()

    @allure.step("Verify page is scrolled up to top header text")
    def verify_scrolled_up(self):
        expect(
            self.page.locator("h2", has_text=re.compile(r"Full-Fledged practice website", re.IGNORECASE)).first
        ).to_be_visible(timeout=15000)

class AuthPage(BasePage):
    @allure.step("Verify 'New User Signup!' header is visible")
    def verify_signup_visible(self):
        expect(self.page.locator("h2", has_text="New User Signup!")).to_be_visible()

    @allure.step("Verify 'Login to your account' header is visible")
    def verify_login_visible(self):
        expect(self.page.locator("h2", has_text="Login to your account")).to_be_visible()

    @allure.step("Enter name '{name}' and email '{email}' for signup")
    def signup(self, name: str, email: str):
        self.page.locator("[data-qa='signup-name']").fill(name)
        self.page.locator("[data-qa='signup-email']").fill(email)
        self.page.locator("[data-qa='signup-button']").click()

    @allure.step("Login with email '{email}' and password")
    def login(self, email: str, password: str):
        self.page.locator("[data-qa='login-email']").fill(email)
        self.page.locator("[data-qa='login-password']").fill(password)
        self.page.locator("[data-qa='login-button']").click()

    @allure.step("Fill account information details and submit")
    def fill_account_details(self, password: str):
        expect(self.page.locator("b", has_text="Enter Account Information")).to_be_visible(timeout=15000)
        self.page.locator("#id_gender1").check()
        self.page.locator("[data-qa='password']").fill(password)
        self.page.locator("[data-qa='days']").select_option("1")
        self.page.locator("[data-qa='months']").select_option("1")
        self.page.locator("[data-qa='years']").select_option("2000")
        self.page.locator("#newsletter").check()
        self.page.locator("#optin").check()
        self.page.locator("[data-qa='first_name']").fill("Test")
        self.page.locator("[data-qa='last_name']").fill("User")
        self.page.locator("[data-qa='company']").fill("Test Company")
        self.page.locator("[data-qa='address']").fill("123 Test St")
        self.page.locator("[data-qa='country']").select_option("United States")
        self.page.locator("[data-qa='state']").fill("State")
        self.page.locator("[data-qa='city']").fill("City")
        self.page.locator("[data-qa='zipcode']").fill("12345")
        self.page.locator("[data-qa='mobile_number']").fill("1234567890")
        self.page.locator("[data-qa='create-account']").click()

    @allure.step("Verify auth error message: '{message}'")
    def verify_error_message(self, message: str):
        expect(self.page.locator("p", has_text=message)).to_be_visible()

class AccountPage(BasePage):
    @allure.step("Verify account is created and click continue")
    def verify_account_created(self):
        expect(self.page.locator("b", has_text="Account Created!")).to_be_visible(timeout=20000)
        self.page.locator("[data-qa='continue-button']").click()

    @allure.step("Verify user is logged in as '{username}'")
    def verify_logged_in_as(self, username: str):
        expect(self.page.locator("text=Logged in as").locator("b")).to_have_text(username)

    @allure.step("Delete account and click continue")
    def delete_account(self):
        self.page.locator("a", has_text="Delete Account").click()
        expect(self.page.locator("b", has_text="Account Deleted!")).to_be_visible(timeout=20000)
        self.page.locator("[data-qa='continue-button']").click()

    @allure.step("Click logout button")
    def logout(self):
        self.page.locator("a", has_text="Logout").click()

class ContactUsPage(BasePage):
    @allure.step("Verify 'Get In Touch' header is visible")
    def verify_visible(self):
        expect(self.page.locator("h2", has_text=re.compile(r"Get In Touch", re.IGNORECASE))).to_be_visible()

    @allure.step("Fill Contact Us form with name '{name}' and email '{email}'")
    def fill_form(self, name: str, email: str, subject: str, message: str):
        self.page.locator("[data-qa='name']").fill(name)
        self.page.locator("[data-qa='email']").fill(email)
        self.page.locator("[data-qa='subject']").fill(subject)
        self.page.locator("[data-qa='message']").fill(message)

    @allure.step("Upload file, accept alert dialog, and submit form")
    def upload_file_and_submit(self):
        fd, file_path = tempfile.mkstemp(suffix=".txt")
        with os.fdopen(fd, 'w') as f:
            f.write("Test upload")

        self.page.locator("input[name='upload_file']").set_input_files(file_path)

        submit_btn = self.page.locator("[data-qa='submit-button']")
        submit_btn.scroll_into_view_if_needed()

        self.page.once("dialog", lambda dialog: dialog.accept())

        submit_btn.click(force=True)

    @allure.step("Verify Contact Us success message")
    def verify_success(self):        
        success_msg = self.page.locator(".status.alert-success")

        self.page.wait_for_timeout(3000)

        print("Current URL:", self.page.url)
        print("Success text:", success_msg.text_content())

        expect(success_msg).to_contain_text(
            re.compile(
                r"Success! Your details have been submitted successfully",
                re.IGNORECASE,
            ),
            timeout=30000,
        )

class ProductsPage(BasePage):
    @allure.step("Verify 'All Products' header is visible")
    def verify_all_products_visible(self):
        header = self.page.locator("h2.title.text-center").filter(has_text=re.compile(r"All Products", re.IGNORECASE))
        expect(header).to_be_visible(timeout=15000)

    @allure.step("Click 'View Product' for the first product")
    def view_first_product(self):
        first_product_link = self.page.locator(".choose a").first
        first_product_link.scroll_into_view_if_needed()
        first_product_link.click()

    @allure.step("Search product by name: '{product_name}'")
    def search_product(self, product_name: str):
        self.page.locator("#search_product").fill(product_name)
        self.page.wait_for_timeout(1000)
        self.page.locator("#submit_search").click(force=True)
        if "#google_vignette" in self.page.url:
            self.page.goto(self.page.url.split("#")[0], wait_until="domcontentloaded")
        header = self.page.locator("h2.title.text-center", has_text=re.compile(r"SEARCHED PRODUCTS", re.IGNORECASE))
        expect(header).to_be_visible(timeout=20000)

    @allure.step("Add first product to cart")
    def add_to_cart_first_product(self):
        first_product = self.page.locator(".features_items .col-sm-4").nth(0)
        first_product.scroll_into_view_if_needed()
    
        first_product.hover()
        overlay_btn = first_product.locator(".overlay-content .add-to-cart")
        overlay_btn.click()
    
        modal_close = self.page.locator("button.close-modal")
        expect(modal_close).to_be_visible(timeout=20000)
        modal_close.click()
        expect(modal_close).to_be_hidden(timeout=15000)

    @allure.step("Add second product to cart")
    def add_to_cart_second_product(self):
        second_product = self.page.locator(".features_items .col-sm-4").nth(1)
        second_product.scroll_into_view_if_needed()
        
        second_product.hover()
        overlay_btn = second_product.locator(".overlay-content .add-to-cart")
        overlay_btn.click()
        
        modal_close = self.page.locator("button.close-modal")
        expect(modal_close).to_be_visible(timeout=20000)
        modal_close.click()
        expect(modal_close).to_be_hidden(timeout=15000)

    @allure.step("Click category '{category}' and subcategory ID '{subcategory}'")
    def click_category(self, category: str, subcategory: str):
        self.page.locator(f"a[href='#{category}']").click()
        sub_link = self.page.locator(f"a[href='/category_products/{subcategory}']")
        sub_link.wait_for(state="visible") 
        sub_link.click()

    @allure.step("Click brand: '{brand}'")
    def click_brand(self, brand: str):
        self.page.locator(f"a[href='/brand_products/{brand}']").click()

    @allure.step("Add first recommended item to cart")
    def add_recommended_to_cart(self):
        btn = self.page.locator("#recommended-item-carousel .add-to-cart").first
        btn.scroll_into_view_if_needed()
        btn.click()
        
        modal_close = self.page.locator("button.close-modal")
        expect(modal_close).to_be_visible(timeout=20000)
        modal_close.click()
        expect(modal_close).to_be_hidden(timeout=15000)

    @allure.step("Verify all the products related to search '{product_name}' are visible")
    def verify_search_results(self, product_name: str):
        product_titles = self.page.locator(".productinfo p")
        
        expect(product_titles.first).to_be_visible(timeout=15000)
        
        count = product_titles.count()
        for i in range(count):
            expect(product_titles.nth(i)).to_contain_text(re.compile(product_name, re.IGNORECASE))

class ProductDetailPage(BasePage):
    @allure.step("Verify product details (name, category, price, availability) are visible")
    def verify_details_visible(self):
        expect(self.page.locator(".product-information")).to_be_visible(timeout=15000)
        expect(self.page.locator("h2").first).to_be_visible()
        expect(self.page.locator("p", has_text="Category:")).to_be_visible()
        expect(self.page.locator("span", has_text="Rs.").first).to_be_visible()
        expect(self.page.locator("p", has_text="Availability:")).to_be_visible()

    @allure.step("Set product quantity to '{qty}' and click Add to cart")
    def set_quantity_and_add(self, qty: str):
        quantity_input = self.page.locator("#quantity")
        quantity_input.wait_for(state="visible", timeout=10000)
        quantity_input.fill(qty)
        
        add_btn = self.page.locator("button.cart")
        add_btn.scroll_into_view_if_needed()
        add_btn.click()
        
        modal_close = self.page.locator("button.close-modal")
        expect(modal_close).to_be_visible(timeout=20000)
        modal_close.click()
        expect(modal_close).to_be_hidden(timeout=15000)

    @allure.step("Submit product review and verify success message")
    def submit_review(self):
        self.page.locator("#review-form").scroll_into_view_if_needed()
        self.page.locator("#name").fill("Reviewer")
        self.page.locator("#email").fill("rev@test.com")
        self.page.locator("#review").fill("Great product!")
        self.page.locator("#button-review").click()
        
        success_msg = self.page.locator(".alert-success span")
        expect(success_msg).to_contain_text(re.compile(r"Thank you for your review", re.IGNORECASE), timeout=20000)

class CartPage(BasePage):
    @allure.step("Verify shopping cart page is displayed")
    def verify_cart_page(self):
        self.page.reload()
        expect(self.page.locator(".active", has_text="Shopping Cart")).to_be_visible()

    @allure.step("Verify cart contains exact product count: {count}")
    def verify_products_count(self, count: int):
        self.page.reload()
        expect(self.page.locator("tbody tr")).to_have_count(count)

    @allure.step("Click 'Proceed To Checkout' button")
    def proceed_to_checkout(self):
        expect(self.page.locator("tbody tr").first).to_be_visible(timeout=15000)
        btn = self.page.locator(".check_out")
        btn.scroll_into_view_if_needed()
        btn.click()        

    @allure.step("Remove first product from cart")
    def remove_product(self):
        btn = self.page.locator(".cart_quantity_delete").first
        btn.click()

class CheckoutPage(BasePage):
    @allure.step("Verify address details and order review sections are visible")
    def verify_checkout_info(self):
        expect(self.page.locator("h2", has_text="Address Details")).to_be_visible(timeout=20000)
        expect(self.page.locator("h2", has_text="Review Your Order")).to_be_visible()

    @allure.step("Fill comment '{comment}' and click 'Place Order'")
    def place_order(self, comment: str):
        textarea = self.page.locator("textarea[name='message']")
        textarea.scroll_into_view_if_needed()
        textarea.wait_for(state="visible")
        textarea.fill(comment)
        
        place_order_btn = self.page.locator("a[href='/payment']")
        place_order_btn.scroll_into_view_if_needed()
        place_order_btn.click()

    @allure.step("Fill payment details and confirm order")
    def pay_and_confirm(self):
        expect(self.page.locator("[data-qa='pay-button']")).to_be_visible(timeout=20000)
        self.page.locator("[data-qa='name-on-card']").fill("Test Card")
        self.page.locator("[data-qa='card-number']").fill("411111111111")
        self.page.locator("[data-qa='cvc']").fill("123")
        self.page.locator("[data-qa='expiry-month']").fill("12")
        self.page.locator("[data-qa='expiry-year']").fill("2025")
        self.page.locator("[data-qa='pay-button']").click()

    @allure.step("Verify success message 'Order Placed!'")
    def verify_order_placed(self):
        expect(self.page.locator("[data-qa='order-placed']")).to_be_visible(timeout=25000)

    @allure.step("Download invoice file and verify download")
    def download_invoice(self):
        with self.page.expect_download() as download_info:
            self.page.locator("a", has_text="Download Invoice").click()
        assert download_info.value is not None
        self.page.locator("[data-qa='continue-button']").click()