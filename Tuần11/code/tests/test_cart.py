import pytest
from selenium.common.exceptions import NoSuchElementException
from pages.cart_page import CartPage


def test_02_add_to_cart(products):
    products.add_products(2)
    assert products.wait_cart_count(2) == 2


def test_03_drag_and_drop_to_cart(products):
    products.add_products(2)
    products.drag_product_to_cart()
    assert products.wait_cart_count(3) == 3


def test_04_edit_and_remove_from_cart(driver, products):
    products.add_products(2)
    products.drag_product_to_cart()
    assert products.wait_cart_count(3) == 3
    products.open_cart()
    cart = CartPage(driver)
    cart.remove_first_product()
    assert cart.wait_cart_count(2) == 2
    cart.remove_all_products()
    assert cart.wait_cart_count(0) == 0


def test_05_verify_exception_when_cart_empty(driver, products):
    products.open_cart()
    cart = CartPage(driver)
    assert cart.wait_cart_count(0) == 0
    with pytest.raises(NoSuchElementException):
        cart.remove_button_now()
