from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage
from pages.locators import ProductsLocators as P


class ProductsPage(BasePage):
    def is_displayed(self):
        return self.wait_any(P.HEADER, P.HEADER_TEXT).is_displayed()

    def menu_is_displayed(self):
        return self.find(P.MENU).is_displayed()

    def cart_count(self):
        for badge in self.elements_now(P.BADGE):
            text = badge.text.strip()
            if text.isdigit():
                return int(text)
        return 0

    def wait_cart_count(self, count):
        self.wait.until(lambda _: self.cart_count() == count,
                        message=f"Giỏ hàng chưa đạt {count} sản phẩm")
        return self.cart_count()

    def add_products(self, number):
        start = self.cart_count()
        for index in range(number):
            self.click(P.ADD)
            self.wait_cart_count(start + index + 1)

    def open_cart(self):
        self.click(P.CART)

    def open_menu(self):
        self.click(P.MENU)

    def _drag_positions(self):
        source = self.find_all(P.HANDLE)[-1]
        zones = self.elements_now(P.DROP_ZONE)
        target = zones[0] if zones else self.find(P.HEADER)
        tx = target.location['x'] + target.size['width'] // 2
        ty = target.location['y'] + target.size['height'] // 2
        if not zones:
            tx = self.driver.get_window_size()['width'] // 2
            ty = target.location['y'] + target.size['height'] + 60
        return source, target, tx, ty

    def drag_product_to_cart(self):
        expected = self.cart_count() + 1
        if self.elements_now(P.TOGGLE):
            self.click(P.TOGGLE)
        source, target, _, _ = self._drag_positions()
        try:
            ActionChains(self.driver).click_and_hold(source).pause(0.5).move_to_element(target).release().perform()
            WebDriverWait(self.driver, 3).until(lambda _: self.cart_count() == expected)
            return
        except (TimeoutException, WebDriverException):
            # Giữ cách dự phòng dragGesture của T6; không kéo thêm nếu đã đủ.
            if self.cart_count() == expected:
                return
        source, _, tx, ty = self._drag_positions()
        self.driver.execute_script('mobile: dragGesture', {
            'startX': source.location['x'] + source.size['width'] // 2,
            'startY': source.location['y'] + source.size['height'] // 2,
            'endX': tx, 'endY': ty, 'speed': 1200})
        self.wait_cart_count(expected)

    def first_product_information(self):
        name = self.find_all(P.TITLE)[0]
        price = self.find_all(P.PRICE)[0]
        return name.text, price.text, price.get_attribute('text')

    def scroll_products(self):
        size = self.driver.get_window_size()
        w, h = size['width'], size['height']
        return self.driver.execute_script('mobile: scrollGesture', {
            'left': int(w * .1), 'top': int(h * .25), 'width': int(w * .8),
            'height': int(h * .6), 'direction': 'down', 'percent': .75})

    def product_names(self):
        return [item.text for item in self.find_all(P.TITLE)]

    def visible_images(self):
        return [item for item in self.find_all(P.IMAGES) if item.is_displayed()]

    def screenshot_product(self, path):
        return self.element_screenshot(P.TITLE, path)

    def open_first_product(self):
        name = self.get_text(P.TITLE)
        self.click(P.TITLE)
        return name

    def detail_is_displayed(self):
        return self.wait_any(P.DETAIL, P.DETAIL_TEXT).is_displayed()
