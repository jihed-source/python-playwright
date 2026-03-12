"""
TC-002 | Product Search
---------------------------------------------------------------------------
Scenario : A visitor searches for a product by keyword.
Pre-cond : Site is accessible.
Steps    : Type keyword in the search bar → submit.
Expected : Result list contains products relevant to the search term.
---------------------------------------------------------------------------
"""
import pytest
from playwright.sync_api import Page
from pages.search_cart_page import SearchPage


@pytest.mark.smoke
@pytest.mark.regression
class TestProductSearch:

    def test_search_returns_results(self, page: Page):
        """TC-002-01 — Searching 'apple' returns matching products."""
        search = SearchPage(page)
        search.navigate()
        search.search_from_header("apple")

        assert search.has_results(), "Expected search results but none were found"

        titles = search.get_result_titles()
        assert len(titles) > 0, "Result list is empty"

        # At least one result should relate to the keyword
        keyword_found = any("apple" in t.lower() for t in titles)
        assert keyword_found, (
            f"None of the result titles contain 'apple'. Titles: {titles}"
        )

    def test_search_with_partial_keyword(self, page: Page):
        """TC-002-02 — Partial keyword 'note' surfaces notebook products."""
        search = SearchPage(page)
        search.navigate()
        search.search_from_header("note")

        assert search.has_results(), "Expected results for partial keyword 'note'"
        titles = search.get_result_titles()
        assert len(titles) > 0
