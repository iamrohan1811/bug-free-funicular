import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class RegisterPage:


    def __init__(self, driver):

        self.driver = driver

        self.wait = WebDriverWait(driver, 15)


    def register(self):

        self.driver.find_element(By.LINK_TEXT, "Register").click()


        username = "user" + str(int(time.time()))


        self.wait.until(
            EC.visibility_of_element_located((By.ID, "customer.firstName"))
        ).send_keys("John")


        self.driver.find_element(By.ID, "customer.lastName").send_keys("Doe")

        self.driver.find_element(By.ID, "customer.address.street").send_keys("Street")

        self.driver.find_element(By.ID, "customer.address.city").send_keys("City")

        self.driver.find_element(By.ID, "customer.address.state").send_keys("State")

        self.driver.find_element(By.ID, "customer.address.zipCode").send_keys("123456")

        self.driver.find_element(By.ID, "customer.phoneNumber").send_keys("9999999999")

        self.driver.find_element(By.ID, "customer.ssn").send_keys("123456")

        self.driver.find_element(By.ID, "customer.username").send_keys(username)

        self.driver.find_element(By.ID, "customer.password").send_keys("password")

        self.driver.find_element(By.ID, "repeatedPassword").send_keys("password")


        self.driver.find_element(By.XPATH, "//input[@value='Register']").click()


        return username
