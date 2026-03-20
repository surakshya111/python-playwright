import re
from playwright.sync_api import expect

def test_orangeHRMlogin(page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.wait_for_timeout(2000)  # Wait for the page to load
    page.get_by_placeholder("Username").fill("Admin")
    page.get_by_placeholder("Password").fill("admin123")
    
    page.get_by_role("button", name= "Login").click()
    page.wait_for_timeout(3000)  # Wait for the page to load

    page.keyboard.press("Escape")
    
    dashboard= page.get_by_role("heading",name="Dashboard")
    expect(dashboard).to_be_visible()
    expect(dashboard).to_have_text("Dashboard")
    print("home page has text:",dashboard.inner_text())
    
     