"""Page Objects for Search and Shopping Cart."""
from playwright.sync_api import Page
from pages.base_page import BasePage


class SearchPage(BasePage):
    SEARCH_INPUT   = "#small-searchterms"
    SEARCH_BTN     = ".search-box-button"
    SEARCH_PAGE_INPUT = "#q"
    SEARCH_PAGE_BTN   = ".search-button"
    PRODUCT_TITLES    = ".product-title"
    NO_RESULTS_MSG    = ".no-result"
    SEARCH_RESULTS    = ".search-results"

    def __init__(self, page: Page):
        super().__init__(page)

    def search_from_header(self, keyword: str):
        self.page.fill(self.SEARCH_INPUT, keyword)
        self.page.click(self.SEARCH_BTN)

    def search_from_page(self, keyword: str):
        self.navigate("/search")
        self.page.fill(self.SEARCH_PAGE_INPUT, keyword)
        self.page.click(self.SEARCH_PAGE_BTN)

    def get_result_titles(self) -> list[str]:
        self.page.locator(self.SEARCH_RESULTS).wait_for(timeout=8000)
        elements = self.page.locator(self.PRODUCT_TITLES).all()
        return [el.inner_text() for el in elements]

    def get_no_results_message(self) -> str:
        self.page.locator(self.NO_RESULTS_MSG).wait_for(timeout=5000)
        return self.page.locator(self.NO_RESULTS_MSG).inner_text()

    def has_results(self) -> bool:
        return self.page.locator(self.PRODUCT_TITLES).count() > 0


class CartPage(BasePage):
    ADD_TO_CART_BTN  = ".add-to-cart-button"
    CART_QTY_LABEL   = ".cart-qty"
    CART_ITEMS       = ".cart-item-row"
    CART_TOTAL       = ".cart-total-right .product-price"
    MINI_CART_COUNT  = ".mini-shopping-cart .count"

    def __init__(self, page: Page):
        super().__init__(page)

    def add_first_product_to_cart(self):
        self.page.locator(self.ADD_TO_CART_BTN).first.click()

    def get_cart_quantity_text(self) -> str:
        self.page.locator(self.CART_QTY_LABEL).wait_for(timeout=5000)
        return self.page.locator(self.CART_QTY_LABEL).inner_text()

    def go_to_cart(self):
        self.navigate("/cart")

    def get_cart_item_count(self) -> int:
        return self.page.locator(self.CART_ITEMS).count()
