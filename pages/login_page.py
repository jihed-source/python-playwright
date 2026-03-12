"""Page Object for the Login page."""
from playwright.sync_api import Page
from pages.base_page import BasePage


class LoginPage(BasePage):
    EMAIL_INPUT    = "#Email"
    PASSWORD_INPUT = "#Password"
    LOGIN_BTN      = ".login-button"
    ERROR_MSG      = ".message-error"
    LOGOUT_LINK    = ".ico-logout"
    ACCOUNT_LINK   = ".ico-account"

    def __init__(self, page: Page):
        super().__init__(page)

    def goto(self):
        self.navigate("/login")

    def login(self, email: str, password: str):
        self.page.fill(self.EMAIL_INPUT, email)
        self.page.fill(self.PASSWORD_INPUT, password)
        self.page.click(self.LOGIN_BTN)

    def get_error_message(self) -> str:
        self.page.locator(self.ERROR_MSG).wait_for(timeout=5000)
        return self.page.locator(self.ERROR_MSG).inner_text()

    def is_logged_in(self) -> bool:
        return self.page.is_visible(self.LOGOUT_LINK)

    def is_account_link_visible(self) -> bool:
        return self.page.is_visible(self.ACCOUNT_LINK)
