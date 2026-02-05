from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class OrderPage(BasePage):

    CANCEL_BUTTON = (
        AppiumBy.ID,
        "coffee.fore2.fore:id/cancel_order_button"
    )

    CONFIRM_CANCEL_BUTTON = (
        AppiumBy.ID,
        "coffee.fore2.fore:id/confirm_cancel_button"
    )

    ORDER_STATUS = (
        AppiumBy.ID,
        "coffee.fore2.fore:id/order_status"
    )

    def cancel_order(self):
        self.tap(self.CANCEL_BUTTON)
        self.tap(self.CONFIRM_CANCEL_BUTTON)

    def get_order_status(self):
        return self.get_text(self.ORDER_STATUS)
