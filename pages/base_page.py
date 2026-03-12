"""Base page with shared methods for all page objects."""
from playwright.sync_api import Page, expect


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, path: str = ""):
        from config import BASE_URL
        self.page.goto(f"{BASE_URL}{path}")

    def get_title(self) -> str:
        return self.page.title()

    def wait_for_url(self, url_part: str):
        self.page.wait_for_url(f"**{url_part}**")

    def is_element_visible(self, selector: str) -> bool:
        return self.page.is_visible(selector)

    def get_notification_bar(self) -> str:
        """Returns text from the success/error notification bar."""
        try:
            bar = self.page.locator(".bar-notification")
            bar.wait_for(timeout=5000)
            return bar.inner_text()
        except Exception:
            return ""
