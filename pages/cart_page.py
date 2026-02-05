from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class CartPage(BasePage):



    DELIVERY_OPTION = (
        AppiumBy.ID,
        "coffee.fore2.fore:id/delivery_option"
    )

    ADDRESS_BUTTON = (
        AppiumBy.ID,
        "coffee.fore2.fore:id/address_button"
    )

    FIRST_ADDRESS = (
        AppiumBy.XPATH,
        "(//android.widget.TextView[@resource-id='coffee.fore2.fore:id/address_name'])[1]"
    )


    CREATE_ORDER_BUTTON = (
        AppiumBy.ID,
        "coffee.fore2.fore:id/text_button"
    )


    def choose_delivery(self):
        self.tap(self.DELIVERY_OPTION)

    def select_first_address(self):
        self.tap(self.ADDRESS_BUTTON)
        self.tap(self.FIRST_ADDRESS)

    def create_order(self):
        self.tap(self.CREATE_ORDER_BUTTON)
