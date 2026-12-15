from playwright.sync_api import expect, Locator, Page


class HomePage:
   
    def __init__(self, page: Page):
        self.page = page
        self.logo= page.locator("#nav-logo-sprites")
        self.search_bar=page.locator("#twotabsearchtextbox")

    def validate_logo(self):
        expect(self.logo).to_be_visible()

    def validate_search_bar(self):
        expect(self.search_bar).to_be_visible()
        expect(self.search_bar).to_be_editable()

    def validate_search(self):
        self.search_bar.fill("laptop")
        self.search_bar.press("Enter")

    def search_for(self, text: str):
        self.page.goto(f"https://www.amazon.com/s?k={text.replace(' ', '+')}")

