from selenium.webdriver.common.by import By


class HeaderLocators:
    LOGIN_AND_REGISTRATION_BUTTON = (By.XPATH, "//button[.//text()[normalize-space()='Вход и регистрация']]")
    CREATE_LISTING_BUTTON = (By.XPATH, "//button[.//text()[normalize-space()='Разместить объявление']]")
    USER_NAME = (By.XPATH, "//*[contains(normalize-space(), 'User')]")
    USER_AVATAR = (By.CSS_SELECTOR, ".circleSmall, .avatarSmall")
    LOGOUT_BUTTON = (By.XPATH, "//button[.//text()[normalize-space()='Выйти']]")


class AuthLocators:
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[normalize-space()='Нет аккаунта']")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[.//text()[normalize-space()='Создать аккаунт']]")
    LOGIN_BUTTON = (By.XPATH, "//button[.//text()[normalize-space()='Войти']]")
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    REPEAT_PASSWORD_INPUT = (By.NAME, "submitPassword")
    ERROR_MESSAGE = (By.XPATH, "//*[normalize-space()='Ошибка']")
    ERROR_INPUTS = (By.CSS_SELECTOR, "div[class*='inputError']")


class ListingLocators:
    TITLE_INPUT = (By.NAME, "name")
    CATEGORY_INPUT = (By.NAME, "category")
    CATEGORY_DROPDOWN_BUTTON = (By.XPATH, "//input[@name='category']/following-sibling::button")
    CITY_INPUT = (By.NAME, "city")
    CITY_DROPDOWN_BUTTON = (By.XPATH, "//input[@name='city']/following-sibling::button")
    NEW_CONDITION_RADIO = (By.XPATH, "//label[normalize-space()='Новый']/preceding-sibling::div")
    USED_CONDITION_RADIO = (By.XPATH, "//label[normalize-space()='Б/У']/preceding-sibling::div")
    DESCRIPTION_TEXTAREA = (By.CSS_SELECTOR, "textarea[name='description']")
    PRICE_INPUT = (By.NAME, "price")
    PUBLISH_BUTTON = (By.XPATH, "//button[.//text()[normalize-space()='Опубликовать']]")
    MY_LISTINGS_TITLE = (By.XPATH, "//*[normalize-space()='Мои объявления']")

    @staticmethod
    def dropdown_option(option_text):
        return By.XPATH, f"//button[.//span[normalize-space()='{option_text}']]"

    @staticmethod
    def listing_title(title):
        return By.XPATH, f"//*[normalize-space()='{title}']"
