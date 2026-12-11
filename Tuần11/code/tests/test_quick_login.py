import pytest
from config import SCREENSHOTS
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


@pytest.fixture
def problem_products(driver):
    LoginPage(driver).login_problem_user()
    page = ProductsPage(driver)
    page.is_displayed()
    return page


def test_tc01_login_problem_user(problem_products):
    assert problem_products.is_displayed()


def test_tc02_check_product_information(problem_products):
    name, price, attribute = problem_products.first_product_information()
    assert name.strip() and price.strip()
    assert attribute is not None


def test_tc03_scroll_products(problem_products):
    # Giữ điều kiện T9: lần cuộn đầu còn có thể cuộn tiếp.
    assert problem_products.scroll_products() is True
    assert len(problem_products.product_names()) > 0


def test_tc04_check_product_images(problem_products):
    assert len(problem_products.visible_images()) > 0


def test_tc05_take_screenshots(problem_products):
    full = SCREENSHOTS / 't9_full_screen.png'
    element = SCREENSHOTS / 't9_product_element.png'
    assert problem_products.screenshot(full) and full.is_file()
    assert problem_products.screenshot_product(element) and element.is_file()
