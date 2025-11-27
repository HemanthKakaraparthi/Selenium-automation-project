from utils.base import BaseTest
from pages.login_page import LoginPage
import time

class TestLogin(BaseTest):

    def test_valid_login(self):
        self.driver.get("https://example.com/login")

        login = LoginPage(self.driver)

        login.enter_username("admin")
        login.enter_password("password123")
        login.click_login()

        time.sleep(2)

        assert "dashboard" in self.driver.current_url
