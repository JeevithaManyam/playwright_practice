from time import sleep

from playwright.sync_api import Playwright, expect
from pytest_playwright.pytest_playwright import browser, context

'''this function is used to locate the elements using placeholder method and assert of hide button functionality'''
def test_UIChecks(playwright:Playwright):
    browser= playwright.chromium.launch(
        executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless= False
    )
    context= browser.new_context()
    page= context.new_page()
#locate the elements using placeholder method and assert of hide button functionality
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    sleep(5)
    page.get_by_role("button", name="Hide").click()
    sleep(5)
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()
    sleep(5)
#handle alerts and popups, alerts are javascript popups , alerts are not web handled so can't able to handle with selenium or playwright.

    page.on("dialog", lambda dialog:dialog.accept())
    page.get_by_role("button", name="Confirm").click()
    sleep(5)

# mouse hovers
    page.locator("#Mouse Hover").hover()
    page.get_by_role("link", name="Top").click()


#framehandling using frame_locator by its frame-id and text validation in entire
    pageframe= page.frame_locator("#courses-iframe")
    pageframe.get_by_role("link", name='All Access plan').click()
    expect(pageframe.locator("body")).to_contain_text("Happy Subscibers!")
    sleep(10)

    #check the price of rice is equal to 37,
    #identify the price column
    #identify rice row
    #extract the price of the rice
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    sleep(15)
    #here finding price column using for loop
    for index in range(page.locator("th").count()):
        if page.locator("th").nth(index).filter(has_text="Price").count()>0:
            priceColValue = index;
            print(f"Price column value is {priceColValue}")
            break
    sleep(10)
    riceRow = page.locator("tr").filter(has_text="Rice")
    print("rice row value is", riceRow)
    rice_price = riceRow.locator("td").nth(priceColValue).text_content()
    print("price of rice is :", rice_price)
    assert rice_price=="37"









