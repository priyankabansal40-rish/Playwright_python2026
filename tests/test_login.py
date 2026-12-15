
from playwright.sync_api import sync_playwright, expect, Page
import pytest
from pages.loginpage import loginPage

from utils import jsonhandling

@pytest.mark.regression
def test_positiveLogin(page: Page, navigateToAmazon):
    loginobj= loginPage(page)
    creds=jsonhandling("testData//creds.json")
    loginobj.loginfunc(creds["positivecreds"]["username"], creds["positivecreds"]["password"])
    expect(page).to_have_title("Amazon.com. Spend less. Smile more.")
   

@pytest.mark.regression
def test_negativeLogin(page: Page, navigateToAmazon):
    loginobj1= loginPage(page)
    creds=jsonhandling("testData//creds.json")
    loginobj1.loginfunc(creds["negativecreds"]["username"], creds["negativecreds"]["password"])
    expect(loginobj1.negativeloginError).to_be_visible(timeout=20000)

    
