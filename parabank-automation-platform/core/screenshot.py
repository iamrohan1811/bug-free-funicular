import os
from datetime import datetime


class ScreenshotManager:

    def __init__(self, driver, test_name):

        self.driver = driver

        self.folder = f"screenshots/{test_name}"

        os.makedirs(self.folder, exist_ok=True)


    def capture(self, step):

        timestamp = datetime.now().strftime("%H-%M-%S-%f")

        file = f"{self.folder}/{step}_{timestamp}.png"

        self.driver.save_screenshot(file)
