# main
# Create a program that stores products in a list of dictionaries.

# Your program should have these functions:
# Function	Responsibility
# add_product()	Add a new product
# display_products()	Display all products
# search_product()	Find a product by name
# update_stock()	Change available stock
# calculate_inventory_value()	Calculate total inventory value
# You don't have to complete this today. Focus on understanding how the functions interact.
products = {}


def add_product(name, price, stock):
    products.update({"name": name, "price": price, "stock": stock})


add_product("laptop", 700000, 4)
print(products)
