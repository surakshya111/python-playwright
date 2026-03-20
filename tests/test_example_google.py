import re
from playwright.sync_api import expect

def test_google_search(page):

    page.goto("https://www.google.com/ncr") # NCR stands for "No Country Redirect" which ensures we get the English version of Google
    page.title()
    print("title is", page.title())
    