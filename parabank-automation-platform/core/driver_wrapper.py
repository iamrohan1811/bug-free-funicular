from selenium import webdriver
from utils.screenshot import ScreenshotUtils


class DriverWrapper:


    def __init__(self, test_name):

        self.driver = webdriver.Chrome()

        self.test_name = test_name


    # open url
    def get(self, url):

        self.driver.get(url)

        ScreenshotUtils.take_screenshot(
            self.driver,
            self.test_name,
            "open_url"
        )


    # find element
    def find_element(self, by, locator):

        element = self.driver.find_element(by, locator)

        ScreenshotUtils.take_screenshot(
            self.driver,
            self.test_name,
            f"find_{locator}"
        )

        return element


    # find elements
    def find_elements(self, by, locator):

        elements = self.driver.find_elements(by, locator)

        ScreenshotUtils.take_screenshot(
            self.driver,
            self.test_name,
            f"find_all_{locator}"
        )

        return elements


    # title
    @property
    def title(self):

        return self.driver.title


    # quit
    def quit(self):

        self.driver.quit()


    # forward everything else
    def __getattr__(self, name):

        return getattr(self.driver, name)
