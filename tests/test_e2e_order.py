from core.driver_factory import create_driver

from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.order_page import OrderPage


def test_cancel_delivery_order():

    driver = create_driver()

    # Import pages
    login = LoginPage(driver)
    home = HomePage(driver)
    product = ProductPage(driver)
    cart = CartPage(driver)
    order = OrderPage(driver)

    # Login
    login.login("85156242894", "134679")

    # Navigating Homepage
    home.choose_delivery()
    home.select_first_store()

    # Choosing Product
    product.select_first_product()
    product.add_to_cart()
    product.open_cart()

    # Choosing Delivery and Address
    cart.choose_delivery()
    cart.select_first_address()
    cart.create_order()

    driver.quit()
