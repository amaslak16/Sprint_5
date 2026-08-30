from selenium.webdriver.support import expected_conditions as ec

from locators import HeaderLocators
from tests.helpers import click, login_user, register_user


class TestLogin:
    def test_login_user(self, wait):
        email, password = register_user(wait)
        click(wait, HeaderLocators.LOGOUT_BUTTON)
        wait.until(ec.visibility_of_element_located(HeaderLocators.LOGIN_AND_REGISTRATION_BUTTON))

        login_user(wait, email, password)

        assert wait.until(ec.visibility_of_element_located(HeaderLocators.USER_AVATAR))
        user_name = wait.until(ec.visibility_of_element_located(HeaderLocators.USER_NAME))
        assert "User" in user_name.text
