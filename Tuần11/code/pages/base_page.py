from pathlib import Path
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException
from config import WAIT_SECONDS


class BasePage:
    def __init__(self, driver, timeout=WAIT_SECONDS):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout, poll_frequency=0.5)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def find_now(self, locator):
        # Không dùng explicit wait khi cần kiểm thử NoSuchElementException.
        return self.driver.find_element(*locator)

    def elements_now(self, locator):
        return self.driver.find_elements(*locator)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def input_text(self, locator, value):
        element = self.find(locator)
        element.clear()
        element.send_keys(value)

    def get_text(self, locator):
        return self.find(locator).text

    def get_attribute(self, locator, name):
        return self.find(locator).get_attribute(name)

    def visible_any(self, locators):
        for locator in locators:
            for element in self.elements_now(locator):
                try:
                    if element.is_displayed():
                        return element
                except StaleElementReferenceException:
                    continue
        return False

    def wait_any(self, *locators):
        return self.wait.until(lambda _: self.visible_any(locators))

    def wait_invisible(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))

    def screenshot(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        return self.driver.save_screenshot(str(path))

    def element_screenshot(self, locator, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        return self.find(locator).screenshot(str(path))
