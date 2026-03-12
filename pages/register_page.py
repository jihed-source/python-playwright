"""Page Object for the Registration page."""
from playwright.sync_api import Page
from pages.base_page import BasePage


class RegisterPage(BasePage):
    # Locators
    FIRST_NAME     = "#FirstName"
    LAST_NAME      = "#LastName"
    EMAIL          = "#Email"
    PASSWORD       = "#Password"
    CONFIRM_PASS   = "#ConfirmPassword"
    REGISTER_BTN   = "#register-button"
    GENDER_MALE    = "#gender-male"
    GENDER_FEMALE  = "#gender-female"
    SUCCESS_MSG    = ".result"
    ERROR_SUMMARY  = ".message-error"
    EMAIL_ERROR    = "#Email-error"

    def __init__(self, page: Page):
        super().__init__(page)

    def goto(self):
        self.navigate("/register")

    def fill_registration_form(
        self,
        first_name: str,
        last_name: str,
        email: str,
        password: str,
        gender: str = "male"
    ):
        if gender.lower() == "male":
            self.page.click(self.GENDER_MALE)
        else:
            self.page.click(self.GENDER_FEMALE)

        self.page.fill(self.FIRST_NAME, first_name)
        self.page.fill(self.LAST_NAME, last_name)
        self.page.fill(self.EMAIL, email)
        self.page.fill(self.PASSWORD, password)
        self.page.fill(self.CONFIRM_PASS, password)

    def submit(self):
        self.page.click(self.REGISTER_BTN)

    def get_success_message(self) -> str:
        self.page.locator(self.SUCCESS_MSG).wait_for(timeout=8000)
        return self.page.locator(self.SUCCESS_MSG).inner_text()

    def get_email_error(self) -> str:
        self.page.locator(self.EMAIL_ERROR).wait_for(timeout=5000)
        return self.page.locator(self.EMAIL_ERROR).inner_text()

    def get_error_summary(self) -> str:
        self.page.locator(self.ERROR_SUMMARY).wait_for(timeout=5000)
        return self.page.locator(self.ERROR_SUMMARY).inner_text()
