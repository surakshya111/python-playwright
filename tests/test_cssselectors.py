#css combinations:
# tag along with id.---> tag#id
#tag along with class ----> tag.class
#tag and any other attrbitue apart from id and class ---> tag[attribute='value']
#tag,class and Attribute ---> tag.class[attribute="value"]


import re
from playwright.sync_api import expect,Page #Page is imported from playwright.sync_api to interact with the web page in a synchronous manner.
                                            #Page is a class that represents a single tab or window in the browser. It provides methods to navigate, interact with elements, and perform various actions on the web page.

def test_cssSelectors(page: Page):          #Page is passed as an argument to the test function, allowing us to perform actions on the web page.
    page.goto("https://demowebshop.tricentis.com/")
    page.locator("input.search-box-text[value= 'Search store']").fill("laptop")
    page.wait_for_timeout(1000)
    page.locator("input.search-box-button").click()      
    page.wait_for_timeout(2000)  # Wait for the page to load
    expect(page.locator("input#Q[type= 'text']")).to_have_value("laptop")      



  # tag along with id combination
   # page.locator("input#small-searchterms").fill("mobile")    
    #page.locator("#small-searchterms").fill("mobile")
   # page.wait_for_timeout(1000)  # Wait for the page to load
    
    # tag and class
    #page.locator(".search-box-text").fill("mobile")
   # page.wait_for_timeout(1000) 
   # page.locator("input[name= q]").fill("clothes")
    #page.wait_for_timeout(1000) 