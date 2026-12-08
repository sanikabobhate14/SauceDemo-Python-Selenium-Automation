import time
from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_input = (By.ID, "user-name")
        self.password_input = (By.ID, "password")
        self.login_btn = (By.ID, "login-button")
        self.error_msg = (By.XPATH, "//h3[@data-test='error']")

    def login(self, username, password):
        self.driver.find_element(*self.username_input).send_keys(username)
        time.sleep(1)
        self.driver.find_element(*self.password_input).send_keys(password)
        time.sleep(1)
        self.driver.find_element(*self.login_btn).click()
        time.sleep(2)

    def get_error_message(self):
        return self.driver.find_element(*self.error_msg).text
