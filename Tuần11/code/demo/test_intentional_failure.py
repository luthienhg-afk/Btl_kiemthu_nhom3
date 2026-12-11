# Chạy riêng để minh họa hook chụp ảnh FAIL của T8.
# Không nằm trong testpaths của bộ ổn định T11.
from pages.base_page import BasePage
from pages.locators import ExceptionLocators as E


def test_menu_not_found_demo(driver):
    BasePage(driver).find_now(E.MISSING_MENU)
