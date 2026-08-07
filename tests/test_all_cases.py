import re
import pytest
import time
from playwright.sync_api import expect
from pages.app_pages import (HomePage, AuthPage, AccountPage, ContactUsPage, ProductsPage, ProductDetailPage, CartPage, CheckoutPage)

@pytest.fixture
def unique_user():
    timestamp = int(time.time() * 1000)
    return {"name": f"User{timestamp}", "email": f"test{timestamp}@domain.com", "pwd": "Password123!"}

BASE_URL = "https://www.automationexercise.com"

@pytest.fixture
def app(page, base_url):
    target_url = base_url or BASE_URL

    page.add_init_script("""
        const style = document.createElement('style');
        style.innerHTML = `
            iframe, 
            ins.adsbygoogle, 
            div[id^='google_ads'], 
            div[id^='ad_'], 
            .fc-consent-root { 
                display: none !important; 
                width: 0 !important; 
                height: 0 !important; 
                pointer-events: none !important; 
                visibility: hidden !important;
                z-index: -2147483648 !important; 
            }
        `;
        document.head.appendChild(style);
    """)

    page.route("**/*google*", lambda route: route.abort())
    page.route("**/*doubleclick*", lambda route: route.abort())
    page.route("**/*fundingchoices*", lambda route: route.abort())
    page.route("**/*googleadservices*", lambda route: route.abort())
    page.route("**/*googlesyndication*", lambda route: route.abort())

    class App:
        def __init__(self):
            self.home = HomePage(page)
            self.auth = AuthPage(page)
            self.acc = AccountPage(page)
            self.contact = ContactUsPage(page)
            self.prod = ProductsPage(page)
            self.prod_detail = ProductDetailPage(page)
            self.cart = CartPage(page)
            self.checkout = CheckoutPage(page)
            self.home.open(target_url)
            self.home.verify_visible()
            
    return App()


# -- TEST CASES --

def test_case_1_register_user(app, unique_user):
    app.home.click_menu_item("Signup / Login")
    app.auth.verify_signup_visible()
    app.auth.signup(unique_user["name"], unique_user["email"])
    app.auth.fill_account_details(unique_user["pwd"])
    app.acc.verify_account_created()
    app.acc.verify_logged_in_as(unique_user["name"])
    app.acc.delete_account()


def test_case_2_login_correct_creds(app, unique_user):
    app.home.click_menu_item("Signup / Login")
    app.auth.signup(unique_user["name"], unique_user["email"])
    app.auth.fill_account_details(unique_user["pwd"])
    app.acc.verify_account_created()
    app.acc.logout()

    app.home.click_menu_item("Signup / Login")
    app.auth.verify_login_visible()
    app.auth.login(unique_user["email"], unique_user["pwd"])
    app.acc.verify_logged_in_as(unique_user["name"])
    app.acc.delete_account()

def test_case_3_login_incorrect_creds(app):
    app.home.click_menu_item("Signup / Login")
    app.auth.verify_login_visible()
    app.auth.login("invalid@email.com", "wrongpassword")
    app.auth.verify_error_message("Your email or password is incorrect!")

def test_case_4_logout_user(app, unique_user):
    app.home.click_menu_item("Signup / Login")
    app.auth.signup(unique_user["name"], unique_user["email"])
    app.auth.fill_account_details(unique_user["pwd"])
    app.acc.verify_account_created()
    
    app.acc.logout()
    app.auth.verify_login_visible()

def test_case_5_register_existing_email(app, unique_user):
    app.home.click_menu_item("Signup / Login")
    app.auth.signup(unique_user["name"], unique_user["email"])
    app.auth.fill_account_details(unique_user["pwd"])
    app.acc.verify_account_created()
    app.acc.logout()

    app.home.click_menu_item("Signup / Login")
    app.auth.signup(unique_user["name"], unique_user["email"])
    app.auth.verify_error_message("Email Address already exist!")

def test_case_6_contact_us_form(app):
    app.home.click_menu_item("Contact Us")
    app.contact.verify_visible()
    app.contact.fill_form("Name", "email@test.com", "Subject", "Message body")
    app.contact.upload_file_and_submit()
    app.contact.verify_success()
    app.home.click_home_navigation()
    app.home.verify_visible()

def test_case_7_verify_test_cases_page(app):
    app.home.click_menu_item("Test Cases")
    expect(app.home.page).to_have_url(re.compile(r"/test_cases$"))

def test_case_8_verify_all_products(app):
    app.home.click_menu_item("Products")
    app.prod.verify_all_products_visible()
    app.prod.view_first_product()
    app.prod_detail.verify_details_visible()

def test_case_9_search_product(app):
    app.home.verify_visible()
    app.home.click_menu_item("Products")
    app.prod.verify_all_products_visible()
    app.prod.search_product("Blue Top")
    app.prod.verify_search_results("Blue Top")

def test_case_10_verify_subscription_home(app):
    app.home.scroll_to_bottom()
    app.home.verify_subscription_visible()
    app.home.subscribe("test@test.com")
    app.home.verify_success_subscription()

def test_case_11_verify_subscription_cart(app):
    app.home.click_menu_item("Cart")
    app.home.scroll_to_bottom()
    app.home.verify_subscription_visible()
    app.home.subscribe("test@test.com")
    app.home.verify_success_subscription()

def test_case_12_add_products_to_cart(app):
    app.home.click_menu_item("Products")
    app.prod.add_to_cart_first_product()
    app.prod.add_to_cart_second_product()
    app.home.click_menu_item("Cart")
    app.cart.verify_products_count(2)

def test_case_13_verify_product_quantity_cart(app):
    app.home.click_menu_item("Products")
    app.prod.view_first_product()
    app.prod_detail.set_quantity_and_add("4")
    app.home.click_menu_item("Cart")
    app.cart.verify_product_quantity("4")

def test_case_14_place_order_register_while_checkout(app, unique_user):
    app.home.click_menu_item("Products")
    app.prod.add_to_cart_first_product()
    app.home.click_menu_item("Cart")
    app.cart.verify_cart_page()
    app.cart.proceed_to_checkout()
    app.cart.click_register_login()
    
    app.auth.signup(unique_user["name"], unique_user["email"])
    app.auth.fill_account_details(unique_user["pwd"])
    app.acc.verify_account_created()
    app.acc.verify_logged_in_as(unique_user["name"])
    
    app.home.click_menu_item("Cart")
    app.cart.proceed_to_checkout()
    app.checkout.verify_checkout_info()
    app.checkout.place_order("Test order")
    app.checkout.pay_and_confirm()
    app.checkout.verify_order_placed()
    app.acc.delete_account()

def test_case_15_place_order_register_before_checkout(app, unique_user):
    app.home.click_menu_item("Signup / Login")
    app.auth.signup(unique_user["name"], unique_user["email"])
    app.auth.fill_account_details(unique_user["pwd"])
    app.acc.verify_account_created()
    
    app.home.click_menu_item("Products")
    app.prod.add_to_cart_first_product()
    app.home.click_menu_item("Cart")
    app.cart.proceed_to_checkout()
    app.checkout.place_order("Test order")
    app.checkout.pay_and_confirm()
    app.checkout.verify_order_placed()
    app.acc.delete_account()

def test_case_16_place_order_login_before_checkout(app, unique_user):
    app.home.click_menu_item("Signup / Login")
    app.auth.signup(unique_user["name"], unique_user["email"])
    app.auth.fill_account_details(unique_user["pwd"])
    app.acc.verify_account_created()
    app.acc.logout()

    app.home.click_menu_item("Signup / Login")
    app.auth.login(unique_user["email"], unique_user["pwd"])
    app.home.click_menu_item("Products")
    app.prod.add_to_cart_first_product()
    app.home.click_menu_item("Cart")
    app.cart.proceed_to_checkout()
    app.checkout.place_order("Test order")
    app.checkout.pay_and_confirm()
    app.checkout.verify_order_placed()
    app.acc.delete_account()

def test_case_17_remove_products_from_cart(app):
    app.home.click_menu_item("Products")
    app.prod.add_to_cart_first_product()
    app.home.click_menu_item("Cart")
    app.cart.verify_cart_page()
    app.cart.remove_product()
    expect(app.cart.page.locator("#empty_cart")).to_be_visible()

def test_case_18_view_category_products(app):
    app.prod.click_category("Women", "1")
    expect(app.prod.page.locator("h2", has_text="Women - Dress Products")).to_be_visible()
    app.prod.click_category("Men", "3")
    expect(app.prod.page.locator("h2", has_text="Men - Tshirts Products")).to_be_visible()

def test_case_19_view_cart_brand_products(app):
    app.home.click_menu_item("Products")
    app.prod.click_brand("Polo")
    expect(app.prod.page.locator("h2", has_text="Brand - Polo Products")).to_be_visible()
    app.prod.click_brand("H&M")
    expect(app.prod.page.locator("h2", has_text="Brand - H&M Products")).to_be_visible()

def test_case_20_search_products_and_verify_cart_after_login(app, unique_user):
    app.home.click_menu_item("Products")
    app.prod.search_product("Blue")
    app.prod.add_to_cart_first_product()
    app.home.click_menu_item("Cart")
    app.cart.verify_products_count(1)
    
    app.home.click_menu_item("Signup / Login")
    app.auth.signup(unique_user["name"], unique_user["email"])
    app.auth.fill_account_details(unique_user["pwd"])
    app.acc.verify_account_created()
    
    app.home.click_menu_item("Cart")
    app.cart.verify_products_count(1)

def test_case_21_add_review_on_product(app):
    app.home.click_menu_item("Products")
    app.prod.view_first_product()
    app.prod_detail.submit_review()

def test_case_22_add_to_cart_from_recommended_items(app):
    app.home.scroll_to_bottom()
    expect(app.home.page.locator("h2", has_text="recommended items")).to_be_visible()
    app.prod.add_recommended_to_cart()
    app.home.click_menu_item("Cart")
    app.cart.verify_products_count(1)

def test_case_23_verify_address_details_in_checkout(app, unique_user):
    app.home.click_menu_item("Signup / Login")
    app.auth.signup(unique_user["name"], unique_user["email"])
    app.auth.fill_account_details(unique_user["pwd"])
    app.acc.verify_account_created()
    app.home.click_menu_item("Products")
    app.prod.add_to_cart_first_product()
    app.home.click_menu_item("Cart")
    app.cart.proceed_to_checkout()
    
    expect(app.cart.page.locator("#address_delivery")).to_contain_text("123 Test St")
    expect(app.cart.page.locator("#address_invoice")).to_contain_text("123 Test St")
    app.acc.delete_account()

def test_case_24_download_invoice_after_purchase(app, unique_user):
    app.home.click_menu_item("Products")
    app.prod.add_to_cart_first_product()
    app.home.click_menu_item("Cart")
    app.cart.proceed_to_checkout()
    app.cart.page.locator("u", has_text="Register / Login").click()
    
    app.auth.signup(unique_user["name"], unique_user["email"])
    app.auth.fill_account_details(unique_user["pwd"])
    app.acc.verify_account_created()
    
    app.home.click_menu_item("Cart")
    app.cart.proceed_to_checkout()
    app.checkout.place_order("Test invoice order")
    app.checkout.pay_and_confirm()
    app.checkout.verify_order_placed()
    app.checkout.download_invoice()
    app.acc.delete_account()

def test_case_25_verify_scroll_up_using_arrow(app):
    app.home.scroll_to_bottom()
    app.home.verify_subscription_visible()
    app.home.click_scroll_up_button()
    app.home.verify_scrolled_up()

def test_case_26_verify_scroll_up_without_arrow(app):
    app.home.scroll_to_bottom()
    app.home.verify_subscription_visible()
    app.home.scroll_to_top()
    app.home.verify_scrolled_up()