from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class DashboardPage(BasePage):

    welcome_text = (By.ID, "welcome")

    def get_welcome_message(self):
        return self.get_text(self.welcome_text)