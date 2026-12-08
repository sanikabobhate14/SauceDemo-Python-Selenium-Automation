from selenium.webdriver.common.by import By

class ProductsPage:
    def __init__(self, driver):
        self.driver = driver
        self.page_title = (By.CLASS_NAME, "title")
        self.add_backpack_btn = (By.ID, "add-to-cart-sauce-labs-backpack")
        self.cart_icon = (By.CLASS_NAME, "shopping_cart_link")

    def get_title(self):
        return self.driver.find_element(*self.page_title).text

    def add_product_and_go_to_cart(self):
        self.driver.find_element(*self.add_backpack_btn).click()
        self.driver.find_element(*self.cart_icon).click()
