import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.checkout_page import CheckoutPage

def get_driver():
    chrome_options = Options()
    chrome_options.add_argument("--incognito")
    chrome_options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    })
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    driver.implicitly_wait(10)
    return driver

# टेस्ट केस 1: Positive End-to-End Order Flow
def test_complete_order_flow():
    driver = get_driver()
    driver.get("https://saucedemo.com")

    login_pg = LoginPage(driver)
    login_pg.login("standard_user", "secret_sauce")

    products_pg = ProductsPage(driver)
    assert products_pg.get_title() == "Products", "Login Fail ho gaya!"
    products_pg.add_product_and_go_to_cart()

    checkout_pg = CheckoutPage(driver)
    checkout_pg.complete_checkout("Shruti", "Sharma", "442001")

    final_message = checkout_pg.get_confirmation_message()
    assert final_message == "Thank you for your order!", "Order complete nahi hua!"
    print("\nTest 1 Passed: Poora E2E Order Test Pass ho gaya!")
    driver.quit()

# टेस्ट केस 2: Negative Login Flow (गलत पासवर्ड चेक करना)
def test_invalid_login():
    driver = get_driver()
    driver.get("https://saucedemo.com")

    login_pg = LoginPage(driver)
    login_pg.login("standard_user", "wrong_password_123")

    error_text = login_pg.get_error_message()
    assert "Username and password do not match" in error_text, "Sahi error message nahi aaya!"
    print("\nTest 2 Passed: Invalid Login Error verify ho gaya!")
    driver.quit()
    
