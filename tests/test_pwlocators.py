import re
from playwright.sync_api import expect,Page
  
def test_pwlocators(page: Page):
    
    """
    
     page.goto("https://demo.nopcommerce.com/")
    
     page.wait_for_timeout(2000)
     logo= page.get_by_alt_text("nopCommerce demo store") #This is a locator method that finds an element based on its alt text. It is commonly used for images or other elements that have an alt attribute.
    
     expect(logo).to_be_visible() # This is an assertion that checks if the logo element is visible on the page. If the logo is not visible, the test will fail.

    # page.get_by_text()
     expect(page.get_by_text("Welcome to our store")).to_be_visible()
     expect(page.get_by_text("Welcome")).to_be_visible()
     expect(page.get_by_text(re.compile(".*Welcome to*."))).to_be_visible() 
     """
     

    # page.get_by_role()
    
    #page.get_by_text("Register").click()
    #regis= page.get_by_role("link",name= "Register")
    #regis.click()
    page.goto("https://demo.nopcommerce.com/register?returnUrl=%2F")
    page.wait_for_timeout(2000)  # Wait for the page to load
    expect(page.get_by_role("heading", name= "Register")).to_be_visible()
    first_name= page.get_by_role("textbox", name="First name")
    first_name.fill("suraksha")
    print ("outrput is", first_name.input_value())

    #page.get_by_label()
    last= page.get_by_label("Last name:")
    last.fill("kumar")
    emailid= page.get_by_label("Email:")
    emailid.fill("suraksha.kumar@example.com")
    page.wait_for_timeout(1000)  # Wait for the page to load
    print(last.input_value())
    print(emailid.input_value())
    
    company= page.get_by_text("Company Details")
    expect(company).to_be_visible()
    print(company.inner_text())
    
    #get_by_placeholder()
    
    """
    search= page.get_by_role("textbox", name= "Search store")
    search.fill("laptop")
    page.wait_for_timeout(1000)  # Wait for the page to load
    print(search.input_value())
              OR
    """
    page.get_by_placeholder("Search store").fill("camera")
    #place.fill("camera")
    page.wait_for_timeout(1000)  # Wait for the page to load
    #print(place.input_value())
    
    
    #page.get_by_title()
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    title= page.get_by_title("Home page link")
    expect(title).to_have_text("Home")
    print(title.inner_text())
   
   # page.get_by_test_id()
   
    expect(page.get_by_test_id("profile-name")).to_have_text("John Doe")