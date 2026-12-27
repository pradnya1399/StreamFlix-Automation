from playwright.sync_api import expect
from pygments.lexers.srcinfo import keywords

from pages.product_page import ProductPage
from pages.home_page import HomePage

def test_navigation_from_homepage_to_productpage(product_page:ProductPage):
    #home_page.click_products()
    #product_page = ProductPage(home_page.page)
    expect(product_page.page, "Product page title mismatched").to_have_title("Automation Exercise - All Products")
    expect(product_page.page, "Product page url mismatched").to_have_url("https://automationexercise.com/products")
    expect(product_page.all_products_heading, "all product heading is not visible").to_be_visible()
    expect(product_page.search_input, "Search input is not visible").to_be_visible()
    expect(product_page.search_button, "Search button is not visible").to_be_visible()
    expect(product_page.category_heading, "Category heading is not visible").to_be_visible()
    expect(product_page.brands_heading, "Brands heading is not visible").to_be_visible()

def test_product_listing(home_page:HomePage):
    home_page.click_products()
    product_page = ProductPage(home_page.page)
    assert product_page.all_product_cards.count() > 0 ,"count is not correct"
    assert product_page.product_names.count() == product_page.all_product_cards.count(),"count mismatched"
    assert product_page.product_prices.count() == product_page.all_product_cards.count(), "Count mismatched"
    expect(product_page.all_product_cards.first,"first product not visible").to_be_visible()
    expect(product_page.all_product_cards.last,"last product not visible").to_be_visible()
    print(f"First product name: {product_page.product_names.first.inner_text()}\nprice: {product_page.product_prices.first.inner_text()}")
    print(f"Last product name: {product_page.product_names.last.inner_text()}\nprice: {product_page.product_prices.last.inner_text()}")
    print(f"All product names: {product_page.product_names.all_inner_texts()}")

def test_individual_product_details(product_page:ProductPage):
    #home_page.click_products()
    #product_page = ProductPage(home_page.page)

    count=0

    #retriving the cards and validation its not empty and visible
    product_cards = product_page.all_product_cards
    expect(product_cards.nth(0)).to_be_visible()
    assert product_cards.count()>0

    #retriving the details like name and price from all cards and storing it
    for i in range(product_cards.count()):

        #retriving the name of every card in string
        name = product_page.get_product_name(i).inner_text()

        #retriving the price of every card in string
        price = product_page.get_product_price(i).inner_text()

        #Assertion on name: validating name is not empty or whitespace
        assert name.strip() ,f"product {i+1}empty product name"

        #Assertion on price:
        #currency prefix starts with RS
        assert price.startswith("Rs."), "Incorrect currency"

        #price only contains digit
        only_digit_price= price.removeprefix("Rs. ").strip()
        assert only_digit_price.isdigit(), "price doesn't contains digit"

        #converting price into integer
        converted_price= int(only_digit_price)

        #Assertion: selling price is greater than zero
        assert converted_price > 0 ,"selling price lower than zero"

        count=count+1

        print(f"product {i+1} | {name} | {price} | PASS")

    print(f"products validated: {count}")


def test_product_search(product_page:ProductPage):
    keyword= "jeans"
    expect(product_page.search_input).to_be_visible()
    expect(product_page.search_input).to_be_editable()
    product_page.search_input.fill(keyword)
    expect(product_page.search_input).to_have_value(keyword)
    product_page.search_button.click()
    expect(product_page.search_product_heading).to_be_visible()
    expect(product_page.search_all_card_products.first).to_be_visible()
    assert product_page.search_all_card_products.count() > 0 , "no records found"
    count = product_page.search_all_card_products.count()
    print(f"Total search results: {count}")
    name =""
    for i in range(count):
        name = product_page.search_all_card_products.nth(i).locator(product_page.product_names).inner_text()
        assert (keyword.lower() in name.lower() )
        print(f"Product {i+1} | {name} | PASS")


def test_negative_search(product_page:ProductPage):
    keyword= "xyznonexistent98765"
    expect(product_page.search_input).to_be_visible()
    expect(product_page.search_input).to_be_editable()
    product_page.search_input.fill(keyword)
    product_page.search_button.click()
    expect(product_page.search_product_heading).to_be_visible()
    expect(product_page.search_all_card_products).to_have_count(0)
    count = product_page.search_all_card_products.count()
    print(f"Search keyword: {keyword}\nTotal search results: {count}\nNo matching products found")

def test_multiple_searches(product_page:ProductPage):
    keywords = ["Jeans", "Dress"]
    for i in range(len(keywords)):
        found = False
        keyword=keywords[i]
        product_page.search_input.fill(keyword)
        product_page.search_button.click()
        expect(product_page.search_all_card_products.first).to_be_visible()
        count = product_page.search_all_card_products.count()
        for j in range(min(5,count)):
            name = product_page.search_all_card_products.nth(j).locator(product_page.product_names).inner_text()
            if keyword in name:
                found=True
                break
        assert found
        print(count)
        product_page.search_input.clear()
        expect(product_page.search_input).to_have_value("")






























