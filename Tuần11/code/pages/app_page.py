from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from config import PACKAGE, BACKGROUND, FOREGROUND
from pages.base_page import BasePage
from pages.locators import AppLocators as A


class AppPage(BasePage):
    def get_app_state(self):
        return self.driver.query_app_state(PACKAGE)

    def wait_state(self, expected):
        self.wait.until(lambda _: self.get_app_state() == expected,
                        message=f"App không đạt state {expected}")
        return self.get_app_state()

    def background(self):
        self.driver.background_app(-1)
        return self.wait_state(BACKGROUND)

    def activate(self):
        self.driver.activate_app(PACKAGE)
        return self.wait_state(FOREGROUND)

    def terminate(self):
        return self.driver.terminate_app(PACKAGE)

    def current_activity(self):
        return self.driver.current_activity

    def notification_visible(self):
        return self.visible_any(A.NOTIFICATIONS)

    def open_notifications(self):
        self.driver.open_notifications()
        return self.wait.until(lambda _: self.notification_visible(),
                               message='Không thấy thanh thông báo; kiểm tra SystemUI locator')

    def close_notifications(self):
        # Chỉ nhấn Back một lần như TC07; không tự activate để che lỗi.
        self.driver.back()
        self.wait.until(lambda _: not self.notification_visible())
        return self.wait_state(FOREGROUND)

    def restore_device(self):
        # Chỉ gọi từ fixture, sau khi đã chụp ảnh minh chứng.
        for _ in range(3):
            if not self.notification_visible():
                break
            self.driver.back()
            try:
                WebDriverWait(self.driver, 3).until(lambda _: not self.notification_visible())
                break
            except TimeoutException:
                continue
        self.wait.until(lambda _: not self.notification_visible())
        self.activate()
