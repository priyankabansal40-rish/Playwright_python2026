from playwright.sync_api import expect


class loginPage:
    def __init__(self, page):
        self.page = page
        self.clickSignIn = page.locator("#nav-link-accountList")
        self.usernameInput = page.get_by_label("Enter mobile number or email")
        self.continueButton = page.locator(".a-button-input")
        self.passwordInput = page.locator("#ap_password")
        self.signinButton = page.locator("#signInSubmit")
        self.negativeloginError = page.locator("div.a-alert-content")
        
    def loginfunc(self, username, password):
        self.clickSignIn.click()
        self.usernameInput.fill(username)
        self.continueButton.click()
        self.passwordInput.fill(password)
        self.signinButton.click()
        
