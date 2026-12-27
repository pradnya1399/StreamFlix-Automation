from playwright.sync_api import Page

class ProductPage:

    def __init__(self, page:Page):
        self.page=page
        self.all_products_heading = page.get_by_role("heading", name="All Products")
        self.search_input = page.get_by_placeholder("Search Product")
        self.search_button = page.locator("#submit_search")
        self.all_product_cards = page.locator(".features_items .product-image-wrapper")
        self.category_heading = page.get_by_role("heading", name="Category")
        self.brands_heading = page.get_by_role("heading", name="Brands")
        self.product_names = page.locator("xpath=//div[@class='productinfo text-center']/p")
        self.product_prices = page.locator(".productinfo h2")
        self.search_product_heading= page.get_by_role("heading", name="Searched Products")
        self.search_all_card_products  = page.locator(".features_items .product-image-wrapper")



    def get_product_name(self,index):
       card = self.all_product_cards.nth(index)
       return  card.locator(self.product_names)

    def get_product_price(self,index):
        card = self.all_product_cards.nth(index)
        return  card.locator(self.product_prices)