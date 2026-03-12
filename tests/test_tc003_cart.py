"""
TC-003 | Add Product to Cart
---------------------------------------------------------------------------
Scenario : A visitor adds a product to the shopping cart.
Pre-cond : Site accessible, product listing page reachable.
Steps    : Open a category → click "Add to cart" on the first product.
Expected : Cart quantity counter increments; product appears in the cart.
---------------------------------------------------------------------------
"""
import pytest
from playwright.sync_api import Page
from pages.search_cart_page import SearchPage, CartPage


@pytest.mark.regression
class TestAddToCart:

    def test_add_product_to_cart_from_search(self, page: Page):
        """TC-003-01 — Search for a product and add it to the cart."""
        search = SearchPage(page)
        cart   = CartPage(page)

        # Search for a known product
        search.navigate()
        search.search_from_header("HTC")
        assert search.has_results(), "No search results — cannot add to cart"

        # Add first result to cart
        cart.add_first_product_to_cart()

        # Verify cart counter updated
        qty_text = cart.get_cart_quantity_text()
        assert "1" in qty_text, (
            f"Cart quantity should show 1 item, but shows: '{qty_text}'"
        )

    def test_cart_page_shows_added_item(self, page: Page):
        """TC-003-02 — Cart page lists the item that was added."""
        search = SearchPage(page)
        cart   = CartPage(page)

        search.navigate()
        search.search_from_header("HTC")
        cart.add_first_product_to_cart()

        cart.go_to_cart()
        item_count = cart.get_cart_item_count()
        assert item_count >= 1, (
            f"Expected at least 1 item in cart, found {item_count}"
        )
