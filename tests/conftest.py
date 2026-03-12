"""Shared pytest fixtures for the entire test suite."""
import pytest
from faker import Faker
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page
import config

fake = Faker()


# ── Browser lifecycle ─────────────────────────────────────────────────────────

@pytest.fixture(scope="session")
def browser_instance():
    with sync_playwright() as pw:
        browser_map = {
            "chromium": pw.chromium,
            "firefox":  pw.firefox,
            "webkit":   pw.webkit,
        }
        launcher = browser_map.get(config.BROWSER, pw.chromium)
        browser  = launcher.launch(
            headless=config.HEADLESS,
            slow_mo=config.SLOW_MO,
        )
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def context(browser_instance: Browser):
    ctx = browser_instance.new_context(
        viewport={"width": 1280, "height": 800},
        base_url=config.BASE_URL,
    )
    yield ctx
    ctx.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext) -> Page:
    pg = context.new_page()
    yield pg
    pg.close()


# ── Data fixtures ─────────────────────────────────────────────────────────────

@pytest.fixture
def valid_user() -> dict:
    """Generate a unique valid user for registration tests."""
    return {
        "first_name": fake.first_name(),
        "last_name":  fake.last_name(),
        "email":      fake.unique.email(),
        "password":   "Test@1234",
        "gender":     "male",
    }


@pytest.fixture
def registered_user() -> dict:
    """A pre-known account that exists on the demo site."""
    return {
        "email":    "demo_qa_user@mailinator.com",
        "password": "Test@1234",
    }
