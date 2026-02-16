import pytest

from core.driver_wrapper import DriverWrapper
from utils.screenshot import ScreenshotUtils


class BaseTest:


    @pytest.fixture(autouse=True)

    def setup(self, request):

        self.driver = DriverWrapper(request.node.name)

        yield

        self.driver.quit()



    def take_screenshot(self, name):

        ScreenshotUtils.take_screenshot(

            self.driver.driver,

            self.driver.test_name,

            name

        )
