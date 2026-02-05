from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class LoginPage(BasePage):

    PHONE = (AppiumBy.ID, "coffee.fore2.fore:id/input_text_input")
    NEXT = (AppiumBy.ID, "coffee.fore2.fore:id/next_button")
    PIN = (AppiumBy.ID, "coffee.fore2.fore:id/pin_edit_text")
    LOGIN_BTN = (AppiumBy.ID, "coffee.fore2.fore:id/login_button")

    def login(self, phone, pin):
        self.type(self.PHONE, phone)
        self.tap(self.NEXT)
        self.type(self.PIN, "pin")
        self.tap(self.LOGIN_BTN)
