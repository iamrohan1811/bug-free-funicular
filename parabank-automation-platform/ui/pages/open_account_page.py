from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class OpenAccountPage:

    def __init__(self, driver):

        self.driver = driver

        self.wait = WebDriverWait(driver, 20)


    def open_account(self):

        # click Open Account link
        self.wait.until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Open New Account"))
        ).click()


        # wait for dropdown to load
        dropdown = self.wait.until(
            EC.presence_of_element_located((By.ID, "fromAccountId"))
        )


        # wait until options available
        self.wait.until(lambda d: len(Select(dropdown).options) > 0)


        Select(dropdown).select_by_index(0)


        # click Open Account button
        self.driver.find_element(By.XPATH, "//input[@value='Open New Account']").click()
