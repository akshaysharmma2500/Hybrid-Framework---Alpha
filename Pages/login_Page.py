from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):

    username = (By.ID, "username")
    password = (By.ID, "password")
    login_btn = (By.ID, "login")

    def login(self, user, pwd):
        self.send_keys(self.username, user)
        self.send_keys(self.password, pwd)
        self.click(self.login_btn)