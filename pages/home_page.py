from appium.webdriver.common.appiumby import AppiumBy
from core.base_page import BasePage


class HomePage(BasePage):

    DELIVERY_BUTTON = (AppiumBy.ID, "coffee.fore2.fore:id/deliveryTitleCard")
    PICKUP_BUTTON = (AppiumBy.ID, "coffee.fore2.fore:id/pickupTitleCard")



    def choose_delivery(self):
        self.tap(self.DELIVERY_BUTTON)

    def choose_pickup(self):
        self.tap(self.PICKUP_BUTTON)

    def select_first_store(self):
        self.tap(self.FIRST_STORE)
