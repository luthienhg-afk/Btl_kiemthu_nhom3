from pages.login_page import LoginPage
from pages.products_page import ProductsPage


def test_01_login(driver):
    LoginPage(driver).login()
    assert ProductsPage(driver).is_displayed()
