from appium import webdriver

def create_driver():

    desired_caps = {
        "platformName": "Android",
        "deviceName": "Android Emulator",
        "automationName": "UiAutomator2",
        "appPackage": "coffee.fore2.fore",
        "appActivity": "com.forecoffee.MainActivity"
    }

    driver = webdriver.Remote(
        "http://localhost:4723",
        desired_caps
    )

    driver.implicitly_wait(10)
    return driver
