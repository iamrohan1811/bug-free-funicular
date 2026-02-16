from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TransferPage:

    def __init__(self, driver):

        self.driver = driver

        self.wait = WebDriverWait(driver, 20)


    def transfer(self):

        # click transfer link
        self.wait.until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Transfer Funds"))
        ).click()


        # wait dropdown
        from_dropdown = self.wait.until(
            EC.presence_of_element_located((By.ID, "fromAccountId"))
        )


        self.wait.until(lambda d: len(Select(from_dropdown).options) > 0)


        Select(from_dropdown).select_by_index(0)


        to_dropdown = self.driver.find_element(By.ID, "toAccountId")


        Select(to_dropdown).select_by_index(0)


        self.driver.find_element(By.ID, "amount").send_keys("100")


        self.driver.find_element(By.XPATH, "//input[@value='Transfer']").click()
