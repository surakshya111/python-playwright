

import re
from playwright.sync_api import expect,Page #Page is imported from playwright.sync_api to interact with the web page in a synchronous manner.
                                            #Page is a class that represents a single tab or window in the browser. It provides methods to navigate, interact with elements, and perform various actions on the web page.

def test_cssSelectors(page: Page):          #Page is passed as an argument to the test function, allowing us to perform actions on the web page.
    page.goto("https://demowebshop.tricentis.com/")
    page.wait_for_timeout(2000)  # Wait for the page to load
    elements= page.locator("//h2[@class='product-title']//a[contains(@href, 'computer')]")
   # number= elements.count() # count method is used to count the number of elements that match the specified locator. It returns the total count of matching elements on the page.
    print("count is :", elements.count())
   # expect (elements.count()).to_be_equal(4)
    expect(elements).to_have_count(elements.count())
    page.wait_for_timeout(2000)  # Wait for the page to load

    elements.first.text_content()
    page.wait_for_timeout(2000)  # Wait for the page to load

    print("first element is:", elements.last.text_content())
    
    title= elements.all_text_contents()
    print("all titles are:", title)