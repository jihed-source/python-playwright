"""
EC-001 | Registration with Invalid Email Format
EC-002 | Search for a Non-Existent Product
---------------------------------------------------------------------------
Edge cases validate that the application gracefully handles bad input
rather than crashing or silently failing.
---------------------------------------------------------------------------
"""
import pytest
from playwright.sync_api import Page
from pages.register_page import RegisterPage
from pages.search_cart_page import SearchPage


@pytest.mark.edge
class TestEdgeCases:

    # ── EC-001: Invalid email on registration ─────────────────────────────

    @pytest.mark.parametrize("bad_email", [
        "notanemail",          # no @ symbol
        "missing@domain",      # no TLD
        "@nodomain.com",       # no local part
        "spaces in@email.com", # spaces
        "double@@at.com",      # double @
    ])
    def test_registration_rejects_invalid_email(
        self, page: Page, bad_email: str
    ):
        """EC-001 — Form should reject malformed email addresses."""
        register = RegisterPage(page)
        register.goto()

        register.fill_registration_form(
            first_name="Test",
            last_name="User",
            email=bad_email,
            password="Test@1234",
        )
        register.submit()

        # The page should NOT redirect to a success URL
        assert "registerresult" not in page.url.lower(), (
            f"Registration succeeded with invalid email '{bad_email}' — it should have failed"
        )

        # Inline validation or error summary must appear
        email_err_visible = page.is_visible(register.EMAIL_ERROR)
        error_summary_visible = page.is_visible(register.ERROR_SUMMARY)

        assert email_err_visible or error_summary_visible, (
            f"No validation error shown for invalid email: '{bad_email}'"
        )

    # ── EC-002: Search for non-existent product ───────────────────────────

    @pytest.mark.parametrize("garbage_term", [
        "xyzproductdoesnotexist123",
        "!@#$%^&*()",
        "     ",               # whitespace only
        "a" * 100,             # extremely long query
    ])
    def test_search_no_results_message(self, page: Page, garbage_term: str):
        """EC-002 — Searching for a non-existent term shows a no-results message."""
        search = SearchPage(page)
        search.search_from_page(garbage_term.strip())

        # If the term is blank the page may not submit — that's acceptable
        if not garbage_term.strip():
            return

        # For non-blank garbage the site should show a helpful no-results message
        assert not search.has_results(), (
            f"Expected no results for '{garbage_term}' but products were returned"
        )

        no_results_msg = search.get_no_results_message()
        assert len(no_results_msg) > 0, (
            "No 'no results' message was shown to the user"
        )
