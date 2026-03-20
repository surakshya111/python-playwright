from playwright.sync_api import sync_playwright
def test_example():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.google.com/")
        title = page.title()
        print("Title is", title)
        browser.close()
        
        
def test_example2():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # headless=False to see the browser
        page = browser.new_page()
        page.wait_for_load_state("load")
        page.goto("https://www.amazon.com")
        page.wait_for_load_state("load")

        title = page.title()
        print("Amazon Page Title:", title)
        browser.close()
