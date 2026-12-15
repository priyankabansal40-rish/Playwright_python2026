import pytest
from playwright.sync_api import expect, Page

from pages.homepage import HomePage


@pytest.mark.smoke
def test_amazon_logo_is_visible(page: Page, navigateToAmazon):
    homepage= HomePage(page)
    homepage.validate_logo()

@pytest.mark.smoke
def test_amazon_search_bar_is_visible_and_editable(page: Page, navigateToAmazon):
    homepage = HomePage(page)
    homepage.validate_search_bar()


@pytest.mark.smoke
def test_amazon_search_bar_accepts_text(page: Page, navigateToAmazon):
    homepage = HomePage(page)
    homepage.validate_search()
