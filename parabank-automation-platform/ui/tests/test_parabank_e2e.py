from core.base_test import BaseTest
from config.config_reader import read_config

from ui.pages.register_page import RegisterPage
from ui.pages.login_page import LoginPage
from ui.pages.home_page import HomePage
from ui.pages.open_account_page import OpenAccountPage
from ui.pages.transfer_page import TransferPage
from ui.pages.billpay_page import BillPayPage
from ui.pages.transaction_page import TransactionPage
from ui.pages.update_profile_page import UpdateProfilePage


class TestParabank(BaseTest):

    def test_full_flow(self):

        config = read_config()

        base_url = config["DEFAULT"]["base_url"]
        password = config["USER"]["password"]

        # Open URL
        self.driver.get(base_url)
        self.take_screenshot("01_open_url")


        # Register
        register = RegisterPage(self.driver)
        username = register.register()
        self.take_screenshot("02_register_complete")


        # Open Account
        OpenAccountPage(self.driver).open_account()
        self.take_screenshot("03_open_account")


        # Transfer Funds
        TransferPage(self.driver).transfer()
        self.take_screenshot("04_transfer_funds")


        # Bill Pay
        BillPayPage(self.driver).pay_bill()
        self.take_screenshot("05_bill_pay")


        # Transaction
        TransactionPage(self.driver).view_transaction()
        self.take_screenshot("06_view_transaction")


        # Update Profile
        UpdateProfilePage(self.driver).update_profile()
        self.take_screenshot("07_update_profile")


        # Logout
        HomePage(self.driver).logout()
        self.take_screenshot("08_logout")


        # Login Again
        LoginPage(self.driver).login(username, password)
        self.take_screenshot("09_login_again")
