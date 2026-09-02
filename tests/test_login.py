
from playwright.sync_api import sync_playwright, expect, Page
import pytest
from pagesapp.loginpage import loginPage

@pytest.mark.regression
def test_positiveLogin(page: Page, navigateToAmazon):
    loginobj= loginPage(page)
    loginobj.loginfunc("4846843812","Testing@123")

@pytest.mark.regression
def test_negativeLogin(page: Page, navigateToAmazon):
    loginobj1= loginPage(page)
    loginobj1.loginfunc("4846843812","Testing@12344")
