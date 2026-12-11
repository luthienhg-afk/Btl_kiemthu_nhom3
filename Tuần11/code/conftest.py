import pytest
from contextlib import contextmanager
from appium import webdriver
from appium.options.android import UiAutomator2Options
from config import SERVER_URL, DEVICE_NAME, UDID, PACKAGE, ACTIVITY, SCREENSHOTS
from pages.app_page import AppPage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


@pytest.fixture
def session_factory(request):
    @contextmanager
    def create(no_reset=False, suffix=''):
        caps = {
            'platformName': 'Android', 'appium:automationName': 'UiAutomator2',
            'appium:deviceName': DEVICE_NAME, 'appium:appPackage': PACKAGE,
            'appium:appActivity': ACTIVITY, 'appium:noReset': no_reset,
            'appium:fullReset': False, 'appium:autoGrantPermissions': True,
            'appium:newCommandTimeout': 300}
        if UDID:
            caps['appium:udid'] = UDID
        driver = webdriver.Remote(SERVER_URL, options=UiAutomator2Options().load_capabilities(caps))
        driver.implicitly_wait(0)
        app = AppPage(driver)
        try:
            app.restore_device()
            yield driver
        finally:
            try:
                app.screenshot(SCREENSHOTS / f'{request.node.name}{suffix}.png')
            except Exception as exc:
                print(f'Không lưu được ảnh: {exc}')
            try:
                app.restore_device()
            finally:
                driver.quit()
    return create


@pytest.fixture
def driver(session_factory):
    with session_factory() as session:
        yield session


@pytest.fixture
def products(driver):
    LoginPage(driver).login()
    page = ProductsPage(driver)
    page.is_displayed()
    return page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.failed and report.when in ('setup', 'call'):
        driver = item.funcargs.get('driver')
        if driver is not None:
            try:
                path = SCREENSHOTS / f'{item.name}_{report.when}_FAILED.png'
                if AppPage(driver).screenshot(path):
                    print(f'Ảnh lỗi: {path}')
            except Exception as exc:
                print(f'Không chụp được ảnh lỗi: {exc}')
