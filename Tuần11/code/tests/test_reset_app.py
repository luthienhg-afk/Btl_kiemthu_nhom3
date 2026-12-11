from pages.app_page import AppPage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.menu_page import MenuPage
from pages.locators import ProductsLocators as P


def test_reset_app_state_clears_cart(driver, products):
    products.add_products(2)
    assert products.wait_cart_count(2) == 2
    MenuPage(driver).reset_app_state()
    assert products.wait_invisible(P.BADGE)
    assert products.cart_count() == 0


def test_app_lifecycle_terminate_and_activate(driver, products):
    app = AppPage(driver)
    app.terminate()
    app.activate()
    LoginPage(driver).login_if_needed()
    assert products.menu_is_displayed()



def test_no_reset_capability_behavior(session_factory):

    # Session 1: Prepare the logged-in state
    with session_factory(
        no_reset=True,
        suffix='_initial'
    ) as first:

        app = AppPage(first)
        app.terminate()
        app.activate()

        LoginPage(first).login_if_needed()

        products = ProductsPage(first)

        assert products.is_displayed()
        assert products.menu_is_displayed()

    # Session 2: Verify that login state is preserved
    with session_factory(
        no_reset=True,
        suffix='_no_reset'
    ) as second:

        products = ProductsPage(second)
        login = LoginPage(second)

        assert products.menu_is_displayed(), (
            "Login session was not preserved"
        )

        assert not login.is_visible_now(), (
            "Application returned to login screen"
        )



def test_cart_persistence_after_restart(driver, products):
    products.add_products(2)
    assert products.wait_cart_count(2) == 2
    app = AppPage(driver)
    app.terminate()
    app.activate()
    LoginPage(driver).login_if_needed()
    products.open_cart()
    cart = CartPage(driver)
    # Giữ nguyên kỳ vọng T7: giỏ trống sau terminate/activate.
    assert cart.backpack_is_absent()
    assert cart.wait_cart_count(0) == 0
