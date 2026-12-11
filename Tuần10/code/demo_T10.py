
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

PACKAGE = "com.swaglabsmobileapp"

# =====================================
# 1. KET NOI APPIUM SERVER
# =====================================

options = UiAutomator2Options()

options.platform_name = "Android"
options.automation_name = "UiAutomator2"
options.device_name = "Android"
options.app_package = PACKAGE
options.app_activity = ".MainActivity"
options.no_reset = False

driver = webdriver.Remote(
    "http://127.0.0.1:4723",
    options=options
)

wait = WebDriverWait(driver, 15)

PRODUCTS = (AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS")

try:

    # =================================
    # 2. DANG NHAP
    # =================================

    wait.until(
        EC.visibility_of_element_located(
            (AppiumBy.ACCESSIBILITY_ID, "test-Username")
        )
    ).send_keys("standard_user")

    driver.find_element(
        AppiumBy.ACCESSIBILITY_ID,
        "test-Password"
    ).send_keys("secret_sauce")

    driver.find_element(
        AppiumBy.ACCESSIBILITY_ID,
        "test-LOGIN"
    ).click()

    wait.until(
        EC.visibility_of_element_located(PRODUCTS)
    )

    print("Dang nhap thanh cong")

    # =================================
    # 3. KIEM TRA TRANG THAI BAN DAU
    # =================================

    wait.until(
        lambda d: d.query_app_state(PACKAGE) == 4
    )

    activity_before = driver.current_activity

    print("Activity ban dau:", activity_before)
    print("Trang thai ban dau: 4")

    # =================================
    # 4. DUA UNG DUNG XUONG NEN
    # =================================

    driver.background_app(-1)

    wait.until(
        lambda d: d.query_app_state(PACKAGE) == 3
    )

    assert driver.query_app_state(PACKAGE) == 3

    print("PASS: Ung dung dang chay nen")

    driver.save_screenshot("01_background.png")

    # =================================
    # 5. MO LAI UNG DUNG
    # =================================

    driver.activate_app(PACKAGE)

    wait.until(
        lambda d: d.query_app_state(PACKAGE) == 4
    )

    wait.until(
        EC.visibility_of_element_located(PRODUCTS)
    )

    activity_after = driver.current_activity

    assert activity_before == activity_after

    print("PASS: Mo lai ung dung thanh cong")
    print("PASS: Ung dung giu nguyen man hinh")

    driver.save_screenshot("02_foreground.png")

    # =================================
    # 6. MO THANH THONG BAO
    # =================================

    driver.open_notifications()

    notification_panel = (
        AppiumBy.ID,
        "com.android.systemui:id/notification_stack_scroller"
    )

    wait.until(
        EC.visibility_of_element_located(notification_panel)
    )

    driver.save_screenshot("03_notifications.png")

    print("PASS: Mo thanh thong bao")

    # =================================
    # 7. DONG THANH THONG BAO
    # =================================

    driver.back()

    wait.until(
        EC.visibility_of_element_located(PRODUCTS)
    )

    wait.until(
        lambda d: d.query_app_state(PACKAGE) == 4
    )

    assert driver.current_activity == activity_before

    driver.save_screenshot("04_after_back.png")

    print("PASS: Dong thanh thong bao")
    print("PASS: Ung dung hoat dong binh thuong")

    print("\nKET QUA KIEM THU T10: PASS")

except Exception as e:

    print("\nKET QUA KIEM THU T10: FAIL")
    print("Chi tiet loi:", e)

    driver.save_screenshot("error.png")
    raise

finally:

    driver.quit()
