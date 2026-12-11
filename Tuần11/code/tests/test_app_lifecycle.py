from config import BACKGROUND, FOREGROUND
from pages.app_page import AppPage
from pages.login_page import LoginPage


def test_tc01_initial_app_state(driver, products):
    assert AppPage(driver).wait_state(FOREGROUND) == FOREGROUND
    assert products.is_displayed()


def test_tc02_background_app(driver, products):
    assert AppPage(driver).background() == BACKGROUND


def test_tc03_activate_app(driver, products):
    app = AppPage(driver)
    app.background()
    assert app.activate() == FOREGROUND
    assert products.is_displayed()


def test_tc04_compare_activity(driver, products):
    app = AppPage(driver)
    before = app.current_activity()
    assert before
    app.background()
    app.activate()
    assert products.is_displayed()
    assert app.current_activity() == before


def test_tc05_preserve_login_session(driver, products):
    app = AppPage(driver)
    app.background()
    app.activate()
    assert products.is_displayed()
    assert not LoginPage(driver).is_visible_now()


def test_tc06_open_notifications(driver, products):
    assert AppPage(driver).open_notifications().is_displayed()


def test_tc07_close_notifications(driver, products):
    app = AppPage(driver)
    app.open_notifications()
    assert app.close_notifications() == FOREGROUND
    assert not app.notification_visible()
    assert products.is_displayed()


def test_tc08_interact_after_notifications(driver, products):
    app = AppPage(driver)
    app.open_notifications()
    app.close_notifications()
    assert products.is_displayed()
    assert products.open_first_product().strip()
    assert products.detail_is_displayed()
