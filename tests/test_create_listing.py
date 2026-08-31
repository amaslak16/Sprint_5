from uuid import uuid4

from selenium.webdriver.support import expected_conditions as ec

from locators import HeaderLocators, ListingLocators
from helpers import choose_condition, click, fill, register_user, select_dropdown_option


class TestCreateListing:
    def test_create_listing_authorized_user(self, wait):
        register_user(wait)
        title = f"Selenium test listing {uuid4().hex[:8]}"

        click(wait, HeaderLocators.CREATE_LISTING_BUTTON)
        fill(wait, ListingLocators.TITLE_INPUT, title)
        select_dropdown_option(wait, ListingLocators.CATEGORY_DROPDOWN_BUTTON, "Книги")
        choose_condition(wait, ListingLocators.USED_CONDITION_RADIO)
        select_dropdown_option(wait, ListingLocators.CITY_DROPDOWN_BUTTON, "Казань")
        fill(wait, ListingLocators.DESCRIPTION_TEXTAREA, "Описание товара для автотеста")
        fill(wait, ListingLocators.PRICE_INPUT, "1500")
        click(wait, ListingLocators.PUBLISH_BUTTON)

        wait.until(ec.url_to_be("https://qa-desk.education-services.ru/"))
        click(wait, HeaderLocators.USER_AVATAR)
        wait.until(ec.visibility_of_element_located(ListingLocators.MY_LISTINGS_TITLE))

        listing_title = wait.until(
            ec.visibility_of_element_located(ListingLocators.listing_title(title))
        )
        assert listing_title.text == title
