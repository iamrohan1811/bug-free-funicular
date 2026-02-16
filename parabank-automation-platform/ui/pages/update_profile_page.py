from selenium.webdriver.common.by import By

class UpdateProfilePage:

    def __init__(self,driver):

        self.driver=driver

    def update_profile(self):

        self.driver.find_element(By.LINK_TEXT,"Update Contact Info").click()

        self.driver.find_element(By.ID,"customer.phoneNumber").clear()

        self.driver.find_element(By.ID,"customer.phoneNumber").send_keys("8888888888")

        self.driver.find_element(By.XPATH,"//input[@value='Update Profile']").click()
