import os
from datetime import datetime


class ScreenshotUtils:


    @staticmethod
    def take_screenshot(driver, test_name, step_name):

        folder = f"screenshots/{test_name}"

        if not os.path.exists(folder):

            os.makedirs(folder)


        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")


        file_name = f"{folder}/{step_name}_{timestamp}.png"


        driver.save_screenshot(file_name)


        print(f"Screenshot saved: {file_name}")
