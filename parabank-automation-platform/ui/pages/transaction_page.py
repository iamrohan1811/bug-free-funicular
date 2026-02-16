from selenium.webdriver.common.by import By

class TransactionPage:

    def __init__(self,driver):

        self.driver=driver

    def view_transaction(self):

        self.driver.find_element(By.LINK_TEXT,"Accounts Overview").click()
