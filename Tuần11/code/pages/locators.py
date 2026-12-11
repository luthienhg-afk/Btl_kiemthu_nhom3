from appium.webdriver.common.appiumby import AppiumBy


def aid(value):
    return (AppiumBy.ACCESSIBILITY_ID, value)


class LoginLocators:
    USERNAME = aid("test-Username")
    PASSWORD = aid("test-Password")
    LOGIN = aid("test-LOGIN")


class ProductsLocators:
    HEADER = aid("test-PRODUCTS")
    HEADER_TEXT = (AppiumBy.XPATH, "//*[@text='PRODUCTS']")
    ADD = aid("test-ADD TO CART")
    REMOVE = aid("test-REMOVE")
    CART = aid("test-Cart")
    MENU = aid("test-Menu")
    BADGE = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='test-Cart']//android.widget.TextView")
    TOGGLE = aid("test-Toggle")
    HANDLE = aid("test-Drag Handle")
    DROP_ZONE = aid("test-Cart drop zone")
    TITLE = aid("test-Item title")
    PRICE = aid("test-Price")
    IMAGES = (AppiumBy.CLASS_NAME, "android.widget.ImageView")
    DETAIL = aid("test-BACK TO PRODUCTS")
    DETAIL_TEXT = (AppiumBy.XPATH, "//*[@text='BACK TO PRODUCTS']")


class CartLocators:
    REMOVE = ProductsLocators.REMOVE
    CONFIRM = (AppiumBy.ID, "android:id/button1")
    BACKPACK = (AppiumBy.XPATH, "//*[@text='Sauce Labs Backpack' or @content-desc='Sauce Labs Backpack']")


class MenuLocators:
    RESET = aid("test-RESET APP STATE")
    LOGOUT = aid("test-LOGOUT")


class AppLocators:
    NOTIFICATIONS = tuple((AppiumBy.ID, "com.android.systemui:id/" + name) for name in (
        "notification_stack_scroller", "notification_panel", "notification_panel_view",
        "notification_container_parent"))


class ExceptionLocators:
    MISSING = aid("element_not_exist")
    MISSING_MENU = aid("menu_not_exist")
