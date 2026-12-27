from playwright.sync_api import Page

class HomePage:

    def __init__(self,page:Page):
        self.page = page
        self.home_link = self.page.locator('a[href="/"]').filter(has_text="Home")
        self.product_link = self.page.locator("header").get_by_role("link", name="Products")
        self.cart_link = self.page.locator("header").get_by_role("link", name="Cart")
        self.signup_login_link = self.page.get_by_role("link", name="Signup / Login")
        self.test_cases_link = self.page.locator("header").get_by_role("link", name="Test Cases")
        self.api_testing_link = self.page.locator('a[href="/api_list"]').filter(has_text="API Testing")
        self.video_tutorial_link = self.page.get_by_role("link", name="Video Tutorials")
        self.contact_us_link = self.page.get_by_role("link", name="Contact us")

    def click_products(self):
         self.product_link.click()


    def click_cart(self):
        self.cart_link.click()

    def click_signup_login(self):
        self.signup_login_link.click()

    def click_contact_us(self):
        self.contact_us_link.click()

    def click_api_testing(self):
        self.api_testing_link.click()

    def get_navigation_links(self):
        navigation_links = [
            self.home_link,
            self.product_link,
            self.cart_link,
            self.signup_login_link,
            self.api_testing_link,
            self.video_tutorial_link,
            self.contact_us_link,
            self.test_cases_link
        ]
        return navigation_links





