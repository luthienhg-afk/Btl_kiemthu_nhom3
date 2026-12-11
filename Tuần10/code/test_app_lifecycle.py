import os
from pathlib import Path

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import (
    StaleElementReferenceException, TimeoutException, WebDriverException,
)
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# 1. Cấu hình (sửa nếu khác môi trường tuần 9)
SERVER_URL = os.getenv("APPIUM_SERVER_URL", "http://127.0.0.1:4723")
DEVICE_NAME = os.getenv("ANDROID_DEVICE_NAME", "Android")
UDID = os.getenv("ANDROID_UDID", "")  # Ví dụ: emulator-5554
PACKAGE = "com.swaglabsmobileapp"
ACTIVITY = ".MainActivity"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"
WAIT_SECONDS = 20
BACKGROUND = 3
FOREGROUND = 4
SCREENSHOTS = Path(__file__).resolve().parent / "screenshots"

USERNAME_FIELD = (AppiumBy.ACCESSIBILITY_ID, "test-Username")
PASSWORD_FIELD = (AppiumBy.ACCESSIBILITY_ID, "test-Password")
LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-LOGIN")
PRODUCTS = (AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS")
PRODUCTS_TEXT = (AppiumBy.XPATH, "//*[@text='PRODUCTS']")
ITEM_TITLE = (AppiumBy.ACCESSIBILITY_ID, "test-Item title")
DETAIL = (AppiumBy.ACCESSIBILITY_ID, "test-BACK TO PRODUCTS")
DETAIL_TEXT = (AppiumBy.XPATH, "//*[@text='BACK TO PRODUCTS']")

# Resource ID của thanh thông báo có thể thay đổi theo bản Android.
# Có thể bổ sung ID đúng lấy từ Appium Inspector vào danh sách này.
NOTIFICATION_LOCATORS = (
    (AppiumBy.ID, "com.android.systemui:id/notification_stack_scroller"),
    (AppiumBy.ID, "com.android.systemui:id/notification_panel"),
    (AppiumBy.ID, "com.android.systemui:id/notification_panel_view"),
    (AppiumBy.ID, "com.android.systemui:id/notification_container_parent"),
)

SCREENSHOT_NAMES = {
    "test_tc01_initial_app_state": "tc01_initial_state.png",
    "test_tc02_background_app": "tc02_background.png",
    "test_tc03_activate_app": "tc03_foreground.png",
    "test_tc04_compare_activity": "tc04_activity.png",
    "test_tc05_preserve_login_session": "tc05_login_session.png",
    "test_tc06_open_notifications": "tc06_notifications.png",
    "test_tc07_close_notifications": "tc07_after_back.png",
    "test_tc08_interact_after_notifications": "tc08_product_detail.png",
}


# 2. Explicit Waits và các hàm hỗ trợ

def wait_for(driver):
    return WebDriverWait(driver, WAIT_SECONDS, poll_frequency=0.5)


def visible_any(driver, locators):
    """Trả về phần tử hiển thị đầu tiên hoặc False để WebDriverWait chờ tiếp."""
    for locator in locators:
        for element in driver.find_elements(*locator):
            try:
                if element.is_displayed():
                    return element
            except StaleElementReferenceException:
                continue
    return False


def wait_state(driver, expected):
    """Chờ trạng thái ứng dụng, rồi trả về trạng thái thực tế."""
    wait_for(driver).until(
        lambda d: d.query_app_state(PACKAGE) == expected,
        message=f"Ứng dụng không đạt trạng thái {expected}",
    )
    state = driver.query_app_state(PACKAGE)
    print(f"App state: {state} (expected: {expected})")
    assert state == expected, f"Expected {expected}, actual {state}"
    return state


def wait_products(driver):
    """Xác nhận màn hình danh sách sản phẩm, không chỉ dựa vào Activity."""
    return wait_for(driver).until(
        lambda d: visible_any(d, (PRODUCTS, PRODUCTS_TEXT)),
        message="Không tìm thấy màn hình PRODUCTS",
    )


def login(driver):
    wait = wait_for(driver)
    username = wait.until(
        EC.visibility_of_element_located(USERNAME_FIELD),
        message="Không tìm thấy ô Username khi chuẩn bị đăng nhập",
    )
    username.clear()
    username.send_keys(USERNAME)
    password = wait.until(EC.visibility_of_element_located(PASSWORD_FIELD))
    password.clear()
    password.send_keys(PASSWORD)
    wait.until(EC.element_to_be_clickable(LOGIN_BUTTON)).click()
    wait_products(driver)
    print("Đăng nhập standard_user thành công")


def send_to_background(driver):
    driver.background_app(-1)
    wait_state(driver, BACKGROUND)


def reopen_app(driver):
    driver.activate_app(PACKAGE)
    wait_state(driver, FOREGROUND)


def notification_visible(driver):
    return visible_any(driver, NOTIFICATION_LOCATORS)


def open_notification_panel(driver):
    driver.open_notifications()
    return wait_for(driver).until(
        notification_visible,
        message="Không tìm thấy thanh thông báo; kiểm tra resource-id bằng Inspector",
    )


def close_notification_panel(driver):
    driver.back()
    wait_for(driver).until(
        lambda d: not notification_visible(d),
        message="Thanh thông báo chưa đóng",
    )
    wait_state(driver, FOREGROUND)
    wait_products(driver)


# Chỉ dùng trong setup/teardown, KHÔNG dùng để thay thế kiểm tra Back ở TC07/TC08.
def restore_device(driver):
    """Đóng thanh thông báo nếu còn mở và đưa Swag Labs lên foreground."""
    for _ in range(3):
        if not notification_visible(driver):
            break
        driver.back()
        try:
            WebDriverWait(driver, 3, poll_frequency=0.3).until(
                lambda d: not notification_visible(d)
            )
            break
        except TimeoutException:
            # Một số bản Android cần Back thêm lần nữa nếu shade mở rộng.
            continue

    wait_for(driver).until(
        lambda d: not notification_visible(d),
        message="Không thể đóng thanh thông báo khi khôi phục thiết bị",
    )
    driver.activate_app(PACKAGE)
    wait_for(driver).until(
        lambda d: d.query_app_state(PACKAGE) == FOREGROUND,
        message="Không thể đưa Swag Labs lên foreground khi khôi phục thiết bị",
    )


# 3. Remote WebDriver + fixture: mỗi test khởi tạo và đăng nhập riêng

@pytest.fixture(scope="function")
def driver(request):
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = DEVICE_NAME
    options.app_package = PACKAGE
    options.app_activity = ACTIVITY
    options.no_reset = False
    options.full_reset = False
    if UDID:
        options.udid = UDID

    session = webdriver.Remote(SERVER_URL, options=options)
    SCREENSHOTS.mkdir(parents=True, exist_ok=True)
    try:
        # Dọn trạng thái còn sót từ lần chạy trước (kể cả lần chạy bị ngắt).
        restore_device(session)
        login(session)
        yield session
    finally:
        # Chụp trạng thái cuối kể cả khi test thất bại; đối chiếu log pytest
        # để phân biệt ảnh PASS, FAIL hoặc lỗi chuẩn bị môi trường.
        filename = SCREENSHOT_NAMES[request.node.name]
        path = SCREENSHOTS / filename
        try:
            if session.save_screenshot(str(path)):
                print(f"Ảnh minh chứng: {path}")
            else:
                print(f"Cảnh báo: không lưu được ảnh {path}")
        except (WebDriverException, OSError) as exc:
            print(f"Cảnh báo chụp ảnh: {exc}")
        finally:
            # Chụp ảnh TRƯỚC khi dọn dẹp để TC02/TC06 vẫn có minh chứng đúng.
            try:
                restore_device(session)
            except WebDriverException as exc:
                print(f"Cảnh báo khôi phục thiết bị: {exc}")
            finally:
                session.quit()


# 4. Tám test case độc lập theo notes_T10.md

def test_tc01_initial_app_state(driver):
    """TC01: Sau khi đăng nhập, ứng dụng ở Foreground (4)."""
    assert wait_state(driver, FOREGROUND) == FOREGROUND
    assert wait_products(driver).is_displayed()


def test_tc02_background_app(driver):
    """TC02: Đưa ứng dụng xuống nền, trạng thái phải bằng 3."""
    driver.background_app(-1)
    assert wait_state(driver, BACKGROUND) == BACKGROUND


def test_tc03_activate_app(driver):
    """TC03: Từ Background, mở lại ứng dụng và kiểm tra Foreground (4)."""
    send_to_background(driver)
    driver.activate_app(PACKAGE)
    assert wait_state(driver, FOREGROUND) == FOREGROUND
    assert wait_products(driver).is_displayed()


def test_tc04_compare_activity(driver):
    """TC04: Activity trước và sau khi mở lại ứng dụng phải giống nhau."""
    activity_before = driver.current_activity
    assert activity_before, "Không đọc được Activity ban đầu"
    print(f"Activity trước: {activity_before}")

    send_to_background(driver)
    reopen_app(driver)
    wait_products(driver)

    activity_after = driver.current_activity
    print(f"Activity sau: {activity_after}")
    assert activity_before == activity_after, "Activity bị thay đổi"


def test_tc05_preserve_login_session(driver):
    """TC05: Sau khi mở lại, không phải đăng nhập lại, PRODUCTS vẫn hiện."""
    send_to_background(driver)
    reopen_app(driver)

    assert wait_products(driver).is_displayed()
    assert not visible_any(driver, (USERNAME_FIELD, LOGIN_BUTTON)), (
        "Ứng dụng quay về màn hình đăng nhập"
    )


def test_tc06_open_notifications(driver):
    """TC06: Mở thanh thông báo và kiểm tra phần tử SystemUI hiển thị."""
    driver.open_notifications()
    panel = wait_for(driver).until(
        notification_visible,
        message="Không tìm thấy thanh thông báo Android",
    )
    assert panel.is_displayed()


def test_tc07_close_notifications(driver):
    """TC07: Nhấn Back, thanh thông báo biến mất và quay lại PRODUCTS."""
    open_notification_panel(driver)
    driver.back()
    wait_for(driver).until(lambda d: not notification_visible(d))
    assert not notification_visible(driver), "Thanh thông báo vẫn hiển thị"
    assert wait_state(driver, FOREGROUND) == FOREGROUND
    assert wait_products(driver).is_displayed()


def test_tc08_interact_after_notifications(driver):
    """TC08: Sau khi đóng thông báo, chọn được sản phẩm và mở chi tiết."""
    open_notification_panel(driver)
    close_notification_panel(driver)

    item = wait_for(driver).until(EC.element_to_be_clickable(ITEM_TITLE))
    product_name = item.text
    print(f"Sản phẩm được chọn: {product_name}")
    item.click()
    detail = wait_for(driver).until(
        lambda d: visible_any(d, (DETAIL, DETAIL_TEXT)),
        message="Không mở được màn hình chi tiết sản phẩm",
    )
    assert detail.is_displayed(), "Màn hình chi tiết không hiển thị"
