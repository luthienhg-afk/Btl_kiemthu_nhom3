from selenium.common.exceptions import NoAlertPresentException
from pages.products_page import ProductsPage
from pages.locators import CartLocators as C


class CartPage(ProductsPage):
    def remove_first_product(self):
        previous = self.cart_count()
        self.click(C.REMOVE)
        try:
            self.driver.switch_to.alert.accept()
        except NoAlertPresentException:
            if self.elements_now(C.CONFIRM):
                self.click(C.CONFIRM)
        self.wait_cart_count(previous - 1)

    def remove_all_products(self):
        # Giới hạn theo số lượng ban đầu, tránh vòng lặp vô hạn.
        for _ in range(self.cart_count()):
            self.remove_first_product()

    def remove_button_now(self):
        return self.find_now(C.REMOVE)

    def backpack_is_absent(self):
        return self.wait_invisible(C.BACKPACK)
