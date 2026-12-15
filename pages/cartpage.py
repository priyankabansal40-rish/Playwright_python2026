from playwright.sync_api import Locator, Page, expect


class CartPage:
    """Page object for Amazon cart operations and validation."""

    def __init__(self, page: Page):
        self.page = page
        self.product_title = page.locator("span#productTitle")
        self.add_to_cart_button = page.locator("#add-to-cart-button")
        self.cart_confirmation = page.locator("#sw-gtc, #NATC_SMART_WAGON_CONF_MSG_SUCCESS")
        self.cart_link = page.locator("#nav-cart")
        self.cart_items = page.locator(".sc-list-item")

    def select_search_result(self, result_index: int = 0) -> str:
        results = self.page.locator("a[href*='/dp/']")
        for index in range(results.count()):
            candidate = results.nth(index)
            title = candidate.inner_text().strip()
            if len(title) >= 20:
                href = candidate.get_attribute("href")
                if href:
                    self.page.goto("https://www.amazon.com" + href)
                    break
        else:
            raise AssertionError("No laptop product link found in search results")

        expect(self.product_title).to_be_visible(timeout=20000)
        return self.product_title.inner_text().strip()

    def add_selected_product_to_cart(self) -> None:
        expect(self.add_to_cart_button).to_be_visible(timeout=20000)
        self.add_to_cart_button.click()

    def open_cart(self) -> None:
        expect(self.cart_link).to_be_visible(timeout=20000)
        self.cart_link.click()

    def validate_product_in_cart(self, product_name: str) -> None:
        title_fragment = " ".join(product_name.split()[:8])
        cart_title = self.page.get_by_text(title_fragment, exact=False).first
        expect(cart_title).to_be_visible(timeout=20000)
