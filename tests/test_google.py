import re
from playwright.sync_api import expect

def test_google_search(page):
    page.wait_for_load_state("load")
    page.goto("https://www.google.com/ncr") # NCR stands for "No Country Redirect" which ensures we get the English version of Google
    try:
        page.get_by_role("button", name="Accept all").click(timeout= 3000)
        print ("pop up accepted") # Accept cookies if the prompt appears
    except:
        print ("no pop up)")  # If the button is not found, we can ignore it and continue
    page.wait_for_load_state("load")
   # page.get_by_role("link", name="English").click()
    page.get_by_role("combobox",name= "Search").fill("playwright")
    page.keyboard.press("Enter")
    page.wait_for_timeout(2000)  # Wait for search results to load
    expect(page).to_have_title(re.compile("playwright34567", re.IGNORECASE))
    print("Title validation passed") 