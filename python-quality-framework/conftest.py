import pytest
from playwright.sync_api import Page

from pages.home_page import HomePage
from pages.product_page import ProductPage
from settings import BASE_URL

@pytest.fixture
def open_browser(page: Page):
    print("\nSetup started")
    page.goto(BASE_URL)
    yield page
    print("Teardown completed")

@pytest.fixture(scope="session")
def execution_setup():
    print("\nAutomation execution started")
    yield
    print("\nAutomation execution completed")

@pytest.fixture()
def home_page(open_browser:Page):
    return HomePage(open_browser)

@pytest.fixture()
def product_page(home_page:HomePage):
    home_page.click_products()
    return ProductPage(home_page.page)

