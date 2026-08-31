from selenium.webdriver.support import expected_conditions as ec

from data import PASSWORD, unique_email
from locators import AuthLocators, HeaderLocators
from helpers import click, fill, register_user


class TestRegistration:
    def test_registration_user(self, wait):
        register_user(wait)

        assert wait.until(ec.visibility_of_element_located(HeaderLocators.USER_AVATAR))
        user_name = wait.until(ec.visibility_of_element_located(HeaderLocators.USER_NAME))
        assert "User" in user_name.text

    def test_registration_with_invalid_email(self, driver, wait):
        click(wait, HeaderLocators.LOGIN_AND_REGISTRATION_BUTTON)
        click(wait, AuthLocators.NO_ACCOUNT_BUTTON)
        fill(wait, AuthLocators.EMAIL_INPUT, "wrong-email")
        click(wait, AuthLocators.CREATE_ACCOUNT_BUTTON)

        error_message = wait.until(ec.visibility_of_element_located(AuthLocators.ERROR_MESSAGE))
        assert error_message.text == "Ошибка"
        assert len(driver.find_elements(*AuthLocators.ERROR_INPUTS)) >= 3

    def test_registration_existing_user(self, driver, wait):
        email = unique_email()
        register_user(wait, email=email)
        click(wait, HeaderLocators.LOGOUT_BUTTON)
        wait.until(ec.visibility_of_element_located(HeaderLocators.LOGIN_AND_REGISTRATION_BUTTON))

        click(wait, HeaderLocators.LOGIN_AND_REGISTRATION_BUTTON)
        click(wait, AuthLocators.NO_ACCOUNT_BUTTON)
        fill(wait, AuthLocators.EMAIL_INPUT, email)
        fill(wait, AuthLocators.PASSWORD_INPUT, PASSWORD)
        fill(wait, AuthLocators.REPEAT_PASSWORD_INPUT, PASSWORD)
        click(wait, AuthLocators.CREATE_ACCOUNT_BUTTON)

        error_message = wait.until(ec.visibility_of_element_located(AuthLocators.ERROR_MESSAGE))
        assert error_message.text == "Ошибка"
        assert len(driver.find_elements(*AuthLocators.ERROR_INPUTS)) >= 3
