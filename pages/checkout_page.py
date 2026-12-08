import time

from selenium.webdriver.common.by import By

class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.checkout_btn = (By.ID, "checkout")
        self.first_name = (By.ID, "first-name")
        self.last_name = (By.ID, "last-name")
        self.postal_code = (By.ID, "postal-code")
        self.continue_btn = (By.ID, "continue")
        self.finish_btn = (By.ID, "finish")
        self.success_msg = (By.CLASS_NAME, "complete-header")

    def complete_checkout(self, fname, lname, zip_code):
        self.driver.find_element(*self.checkout_btn).click()
        self.driver.find_element(*self.first_name).send_keys(fname)
        self.driver.find_element(*self.last_name).send_keys(lname)
        self.driver.find_element(*self.postal_code).send_keys(zip_code)
        time.sleep(3)
        self.driver.find_element(*self.continue_btn).click()
        time.sleep(3)
        self.driver.find_element(*self.finish_btn).click()
        time.sleep(3)
        
    def get_confirmation_message(self):
        return self.driver.find_element(*self.success_msg).text
        time.sleep(4)