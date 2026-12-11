import pytest
from selenium.common.exceptions import (NoSuchElementException, TimeoutException,
                                        StaleElementReferenceException)
from pages.menu_page import MenuPage
from pages.login_page import LoginPage
from pages.base_page import BasePage
from pages.locators import ExceptionLocators as E


def test_logout_success(driver, products):
    MenuPage(driver).logout()
    assert LoginPage(driver).is_displayed()


def test_no_such_element_exception(driver):
    with pytest.raises(NoSuchElementException):
        BasePage(driver).find_now(E.MISSING)


def test_timeout_exception(driver):
    with pytest.raises(TimeoutException):
        BasePage(driver, timeout=5).find(E.MISSING)


def test_stale_element_exception():
    # Minh họa ngoại lệ bằng mô phỏng như T8; không phải stale thật trên UI.
    with pytest.raises(StaleElementReferenceException):
        raise StaleElementReferenceException('Element is no longer attached to the page')


def test_menu_not_found(driver):
    # T8 cố ý FAIL. T11 xác minh ngoại lệ mong đợi, demo FAIL lưu riêng.
    with pytest.raises(NoSuchElementException):
        BasePage(driver).find_now(E.MISSING_MENU)
