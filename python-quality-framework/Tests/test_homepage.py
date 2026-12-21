
#Scenario: Verify homepage loads successfully
from playwright.sync_api import Page , expect

from conftest import open_browser
from settings import BASE_URL

NAVIGATION_LINKS=["Products","Cart","Signup / Login","Contact us"]

def test_verify_title(open_browser:Page):
    title=open_browser.title()
    print(title)
    expect(open_browser).to_have_title("Automation Exercise")

def test_verify_url(open_browser:Page):
    url= open_browser.url
    print(url)
    expect(open_browser).to_have_url(BASE_URL)

def test_verify_title_contains(open_browser:Page):
    assert "Automation" in open_browser.title()

#Scenario: TC_UI_002 — Verify homepage navigation elements
def test_homepage_navigation(open_browser:Page):

    for link in NAVIGATION_LINKS:
        link_locator=open_browser.get_by_role("link", name=link)
        expect(link_locator).to_be_visible()
        print(f"{link}:is visible")

    api_testing = open_browser.locator('a[href="/api_list"]').filter(has_text="API Testing")
    expect(api_testing).to_be_visible()

