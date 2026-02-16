from selenium.webdriver.common.by import By

class BillPayPage:

    def __init__(self,driver):

        self.driver=driver

    def pay_bill(self):

        self.driver.find_element(By.LINK_TEXT,"Bill Pay").click()

        self.driver.find_element(By.NAME,"payee.name").send_keys("Electricity")

        self.driver.find_element(By.NAME,"payee.address.street").send_keys("Street")

        self.driver.find_element(By.NAME,"payee.address.city").send_keys("Delhi")

        self.driver.find_element(By.NAME,"payee.address.state").send_keys("Delhi")

        self.driver.find_element(By.NAME,"payee.address.zipCode").send_keys("110001")

        self.driver.find_element(By.NAME,"payee.phoneNumber").send_keys("9999999999")

        self.driver.find_element(By.NAME,"payee.accountNumber").send_keys("12345")

        self.driver.find_element(By.NAME,"verifyAccount").send_keys("12345")

        self.driver.find_element(By.NAME,"amount").send_keys("50")

        self.driver.find_element(By.XPATH,"//input[@value='Send Payment']").click()
