from uuid import uuid4

from selenium.common import StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as ec

from locators import AuthLocators, HeaderLocators, ListingLocators


PASSWORD = "Qwerty123"


def unique_email():
    return f"test-user-{uuid4().hex[:10]}@example.com"


def click(wait, locator):
    wait.until(ec.element_to_be_clickable(locator)).click()


def scroll_to_element(wait, element):
    driver = getattr(wait, "_driver")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)


def fill(wait, locator, value):
    for _ in range(3):
        try:
            element = wait.until(ec.presence_of_element_located(locator))
            scroll_to_element(wait, element)
            element.clear()
            element.send_keys(value)
            return
        except StaleElementReferenceException:
            continue
    element = wait.until(ec.presence_of_element_located(locator))
    scroll_to_element(wait, element)
    element.clear()
    element.send_keys(value)


def register_user(wait, email=None, password=PASSWORD):
    email = email or unique_email()
    click(wait, HeaderLocators.LOGIN_AND_REGISTRATION_BUTTON)
    click(wait, AuthLocators.NO_ACCOUNT_BUTTON)
    fill(wait, AuthLocators.EMAIL_INPUT, email)
    fill(wait, AuthLocators.PASSWORD_INPUT, password)
    fill(wait, AuthLocators.REPEAT_PASSWORD_INPUT, password)
    click(wait, AuthLocators.CREATE_ACCOUNT_BUTTON)
    wait.until(ec.visibility_of_element_located(HeaderLocators.USER_NAME))
    return email, password


def login_user(wait, email, password=PASSWORD):
    click(wait, HeaderLocators.LOGIN_AND_REGISTRATION_BUTTON)
    fill(wait, AuthLocators.EMAIL_INPUT, email)
    fill(wait, AuthLocators.PASSWORD_INPUT, password)
    click(wait, AuthLocators.LOGIN_BUTTON)
    wait.until(ec.visibility_of_element_located(HeaderLocators.USER_NAME))


def select_dropdown_option(wait, button_locator, option_text):
    click(wait, button_locator)
    click(wait, ListingLocators.dropdown_option(option_text))


def choose_condition(wait, condition_locator):
    radio = wait.until(ec.element_to_be_clickable(condition_locator))
    radio.click()
