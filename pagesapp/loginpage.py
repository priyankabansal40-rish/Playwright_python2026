from playwright.sync_api import sync_playwright, expect, Page
class loginPage:
    def __init__(self,page):
        self.clickSignIn=page.locator("#nav-link-accountList")
        self.usernameInput=page.get_by_label("Enter mobile number or email")
        self.continueButton=page.locator(".a-button-input")
        self.passwordInput=page.locator("#ap_password")
        self.signinButton=page.locator("#signInSubmit")
        self.homePageTitle=page.title()
    


    def loginfunc(self,username,password):
        self.clickSignIn.click()
        self.usernameInput.fill(username)
        self.continueButton.click()
        self.passwordInput(password)
        self.signinButton.click()
        expect(self.homePageTitle).to_have_title("Amazon.com. Spend less. Smile more.")
         
        


