
#Scenario: Verify homepage loads successfully
from playwright.sync_api import expect
from settings import BASE_URL
from pages.home_page import HomePage

def test_verify_title(home_page:HomePage):
    expect(home_page.page).to_have_title("Automation Exercise")

def test_verify_url(home_page:HomePage):
    expect(home_page.page).to_have_url(BASE_URL)

def test_verify_title_contains(home_page:HomePage):
    assert "Automation" in home_page.page.title()

#Scenario: TC_UI_002 — Verify homepage navigation elements
def test_homepage_navigation(home_page:HomePage):
    navigation_links = home_page.get_navigation_links()
    assert len(navigation_links) == 8, "navigation_links count mismatched"
    for link in navigation_links:
        expect(link).to_be_visible()
        print(f"{link.inner_text()}:is visible")

