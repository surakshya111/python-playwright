from playwright.sync_api import sync_playwright

with sync_playwright() as p:  
    browser = p.chromium.launch(headless=False)
    context = browser.new_context() 
    page = context.new_page()
    page.goto("https://www.google.com/")
    page.wait_for_load_state("load")
    title = page.title() 
    #assert(title == "Google", f"Expected 'Google',but got '{title}'")
    print("title is:", title)
    context.close()
    browser.close()
    
    
    
    