from config import USERNAME, PASSWORD, PROBLEM_USER
from pages.base_page import BasePage
from pages.locators import LoginLocators as L, ProductsLocators as P


class LoginPage(BasePage):
    def login(self, username=USERNAME, password=PASSWORD):
        self.input_text(L.USERNAME, username)
        self.input_text(L.PASSWORD, password)
        self.click(L.LOGIN)

    def login_problem_user(self):
        self.login(PROBLEM_USER, PASSWORD)

    def is_displayed(self):
        return self.find(L.LOGIN).is_displayed()

    def is_visible_now(self):
        return bool(self.visible_any((L.USERNAME, L.LOGIN)))

    def login_if_needed(self):
        screen = self.wait_any(L.USERNAME, P.HEADER, P.HEADER_TEXT, P.MENU)
        if self.visible_any((L.USERNAME,)):
            self.login()
