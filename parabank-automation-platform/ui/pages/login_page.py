from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    def __init__(self, driver):

        self.driver = driver

        self.wait = WebDriverWait(driver, 15)


    def login(self, username, password):

        # wait for username field
        self.wait.until(
            EC.visibility_of_element_located((By.NAME, "username"))
        ).send_keys(username)


        self.driver.find_element(By.NAME, "password").send_keys(password)


        self.driver.find_element(By.XPATH, "//input[@value='Log In']").click()
