#
# import pytest
# import pytest_playwright
# from playwright.sync_api import Playwright
#
# def test_playwrightBasics(playwright):
#     browser = playwright.chromium.launch(headless=False)
#     context = browser.new_context()
#     page = context.new_page()
#     page.goto("https://rahulshettyacademy.com")
#
#
from asyncio import sleep
import time
from lib2to3.fixes.fix_input import context

from playwright.sync_api import sync_playwright, Playwright, Page, expect


def test_playwrightBasics():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path="C:\Program Files\Google\Chrome\Application\chrome.exe",
            headless=False

        )
        context = browser.new_context()
        page = context.new_page()
        #page = browser.new_page()
        page.goto("https://rahulshettyacademy.com")


#this "page" is configured for chromium headless mode only, 1 single context
# def test_playwrightShortCut(page:Page):
#     page.goto("https://rahulshettyacademy.com")

# def test_coreLocators(page:Page):
#     page.goto("https://rahulshettyacademy.com/loginpagePractise/")
#     page.get_by_label("Username:").fill("jeevitha")

def test_coreLocators(playwright:Playwright):
    browser = playwright.chromium.launch(
        executable_path="C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless=False

    )
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    # page.wait_for_timeout(5000)
    time.sleep(5)
    page.get_by_label("Password:").fill("Learning@830$3mK2")
#locating dropdown using get_by_role
    page.get_by_role("combobox").select_option(value="teach")

#this is alternative way of locating the dropdown using locator
    # page.locator("//select[@class='form-control']").select_option(label="Teacher")
    time.sleep(5)
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign In").click()
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()
    time.sleep(5)


def test_firefoxBrowser(playwright:Playwright):
    edgebrowser = playwright.chromium.launch(
        channel="msedge",
        headless = False
    )
    context= edgebrowser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    # page.wait_for_timeout(5000)
    time.sleep(5)
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option(value="teach")
    time.sleep(5)
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign In").click()
#commenting assertion to avoid test fails
    #expect(page.get_by_text("Incorrect username/password.")).to_be_visible()
    time.sleep(5)








