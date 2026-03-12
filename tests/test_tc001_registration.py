"""
TC-001 | User Registration
---------------------------------------------------------------------------
Scenario : A new visitor registers a valid account on nopCommerce.
Pre-cond : No existing account with the generated e-mail.
Steps    : Navigate → fill form → submit.
Expected : "Your registration completed" confirmation message is displayed.
---------------------------------------------------------------------------
"""
import pytest
from playwright.sync_api import Page
from pages.register_page import RegisterPage


@pytest.mark.smoke
@pytest.mark.regression
class TestUserRegistration:

    def test_successful_registration(self, page: Page, valid_user: dict):
        """TC-001-01 — Happy path: new user registers successfully."""
        register = RegisterPage(page)
        register.goto()

        register.fill_registration_form(
            first_name=valid_user["first_name"],
            last_name=valid_user["last_name"],
            email=valid_user["email"],
            password=valid_user["password"],
            gender=valid_user["gender"],
        )
        register.submit()

        success_msg = register.get_success_message()
        assert "Your registration completed" in success_msg, (
            f"Expected success message but got: '{success_msg}'"
        )

    def test_registration_page_loads(self, page: Page):
        """TC-001-02 — Registration page renders all required fields."""
        register = RegisterPage(page)
        register.goto()

        assert register.is_element_visible(register.FIRST_NAME),   "First Name field missing"
        assert register.is_element_visible(register.LAST_NAME),    "Last Name field missing"
        assert register.is_element_visible(register.EMAIL),        "Email field missing"
        assert register.is_element_visible(register.PASSWORD),     "Password field missing"
        assert register.is_element_visible(register.CONFIRM_PASS), "Confirm Password field missing"
        assert register.is_element_visible(register.REGISTER_BTN), "Register button missing"
