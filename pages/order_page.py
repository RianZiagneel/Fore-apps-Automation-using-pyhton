from appium.webdriver.common.appiumby import AppiumBy
from core.base_page import BasePage

class OrderPage(BasePage):

    CANCEL_BTN = (AppiumBy.ID, "cancel_order")
    STATUS_LABEL = (AppiumBy.ID, "order_status")

    def cancel_order(self):
        self.tap(self.CANCEL_BTN)

    def get_status(self):
        return self.driver.find_element(*self.STATUS_LABEL).text
