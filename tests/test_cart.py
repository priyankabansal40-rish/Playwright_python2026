import pytest
from playwright.sync_api import Page

from pages.cartpage import CartPage
from pages.homepage import HomePage


@pytest.mark.cart
def test_add_laptop_to_cart(page: Page, navigateToAmazon):
    homepage = HomePage(page)
    cart_page = CartPage(page)

    homepage.search_for("laptop")
    selected_laptop = cart_page.select_search_result()
    cart_page.add_selected_product_to_cart()
    cart_page.open_cart()
    cart_page.validate_product_in_cart(selected_laptop)



