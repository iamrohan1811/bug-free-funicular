from core.base_test import BaseTest


class TestFailureDemo(BaseTest):

    def test_intentional_failure(self):

        self.driver.get("https://parabank.parasoft.com/parabank")

        # Intentional wrong assertion
        assert "Google" in self.driver.title
