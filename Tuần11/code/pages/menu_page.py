from pages.base_page import BasePage
from pages.locators import MenuLocators as M, ProductsLocators as P


class MenuPage(BasePage):
    def open(self):
        self.click(P.MENU)

    def reset_app_state(self):
        self.open()
        self.click(M.RESET)

    def logout(self):
        self.open()
        self.click(M.LOGOUT)
