import pytest
import os
from datetime import datetime


@pytest.fixture
def screenshot(request, driver):

    test_name = request.node.name

    folder = f"screenshots/{test_name}"
    os.makedirs(folder, exist_ok=True)

    def take(step_name):

        timestamp = datetime.now().strftime("%H-%M-%S-%f")

        file_name = f"{folder}/{step_name}_{timestamp}.png"

        driver.save_screenshot(file_name)

    return take
