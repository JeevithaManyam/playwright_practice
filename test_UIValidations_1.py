import time
from time import sleep

from playwright.sync_api import expect
from playwright.sync_api import Playwright

''' in this test_UIValidationDynamicScript function we cover , how to add products to the cart by product name, 
clicking the checkout button and verifying whether product count is matching with the exact number or not using assertions'''

def test_UIValidationDynamicScript(playwright:Playwright):
    browser = playwright.chromium.launch(
        executable_path="C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless= False
    )
    context = browser.new_context()
    page=context.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    time.sleep(5)
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option(value="teach")
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign In").click()
    #expect(page.get_by_text("Incorrect username/password.")).to_be_visible()
    time.sleep(5)
    iphonelocator = page.locator("app-card").filter(has_text="iphone X")
    iphonelocator.get_by_role("button", name="Add ").click()
# below is direct way of locating add button for "iphone X" instead of using app-card
    #page.locator("//a[text()='iphone X']/ancestor::app-card//button[text()= 'Add ']").click()
    nokialocator = page.locator("app-card").filter(has_text="Nokia Edge")
    nokialocator.get_by_role("button", name="Add ").click()
    sleep(5)
    page.get_by_text("Checkout").click()
    expect(page.locator(".media-body")).to_have_count(2)
    sleep(5)

'''here we have scripted on how to handle the child windows using "with" statement and we can get all the 
child window data from .value. 2) and also we have extracted only mail id from a sentence using string methods. we can use assert in python way or using playwright assertions'''

def test_childWindowHandle(playwright:Playwright):
    browser = playwright.chromium.launch(executable_path="C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless= False
    )
    context = browser.new_context()
    page= context.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    with page.expect_popup() as newpageinfo:
        #can't we do this with get_by_role , link
        page.get_by_text("InterviewQues").click()

    childpage = newpageinfo.value
    childpage.wait_for_load_state()
    text = childpage.locator(".red").text_content()
    print(text)
    words= text.split('at')
    print(words[1])
    email= words[1].strip().split(" ")[0]
    print("email id is ",email)
    #expect(childpage.get_by_text(email)).to_be_visible()
    assert email == "mentor@rahulshettyacademy.com"
    sleep(10)
    




