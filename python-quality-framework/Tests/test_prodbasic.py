product = {
    "name": "Blue Top",
    "price": 500,
    "quantity": 2,
    "available": True,
    "category": "Women"
}

#TC01 Verify product name is Blue Top
def test_checkprodname():
    assert product["name"] == "Blue Top" , "Product name mistmactched"

#TC02 Verify price is greater than zero
def test_checkprice():
    assert product["price"]>0, "price is not correct"

#TC03 Verify product availability
def test_checkprodavailable():
    assert product["available"] , "product is not available"

#TC04 	Verify category is Women
def test_checkcategory():
    assert product["category"] == "Women", "Category is not correct"

#TC05 Calculate total price and validate against 1200
def test_calculatetotal():
    total=product["price"] * product["quantity"]
    assert total == 1000, "total price is incorrect"

