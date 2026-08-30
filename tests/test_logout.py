from selenium.webdriver.support import expected_conditions as ec

from locators import HeaderLocators
from tests.helpers import click, register_user


class TestLogout:
    def test_logout_user(self, driver, wait):
        register_user(wait)

        click(wait, HeaderLocators.LOGOUT_BUTTON)

        assert wait.until(ec.visibility_of_element_located(HeaderLocators.LOGIN_AND_REGISTRATION_BUTTON))
        assert not driver.find_elements(*HeaderLocators.USER_NAME)
