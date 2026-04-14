# from playwright._impl._playwright import Playwright
from playwright.sync_api import Playwright


def test_e2e_web_api(playwright:Playwright):
    playwright.