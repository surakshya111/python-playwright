import pytest
def test_example():
        page.goto("https://www.google.com/")
        page.wait_for_load_state("load")
        title = page.title()
        assert title == "Google", f"Expected 'Google' but got '{title}'"
        print("title is correct")
