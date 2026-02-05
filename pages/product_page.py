from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class ProductPage(BasePage):

    FIRST_PRODUCT = (
        AppiumBy.XPATH,
        "//android.widget.FrameLayout[@resource-id='coffee.fore2.fore:id/nav_host_fragment']/androidx.compose.ui.platform.ComposeView/android.view.View/android.view.View/android.view.View[1]/android.view.View[3]/android.view.View[1]"
    )

    SECOND_PRODUCT = (
        AppiumBy.XPATH,
        "//android.widget.FrameLayout[@resource-id='coffee.fore2.fore:id/nav_host_fragment']/androidx.compose.ui.platform.ComposeView/android.view.View/android.view.View/android.view.View[1]/android.view.View[2]/android.view.View[1]"
    )

    ADD_TO_CART_BUTTON = (
        AppiumBy.XPATH,
        "//android.widget.RelativeLayout[@resource-id='coffee.fore2.fore:id/btn_button_pay']/android.widget.LinearLayout"
    )

    VIEW_CART_BUTTON = (
        AppiumBy.ID,
        "coffee.fore2.fore:id/primary_button"
    )


    CART_BUTTON = (
        AppiumBy.ID,
        "coffee.fore2.fore:id/cart_button"
    )

    def select_first_product(self):
        self.tap(self.FIRST_PRODUCT)

    def add_to_cart(self):
        self.tap(self.ADD_TO_CART_BUTTON)

    def open_cart(self):
        self.tap(self.CART_BUTTON)
