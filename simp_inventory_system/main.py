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
products = []


def add_product(name, price, stock):
    """Add a product to the inventory."""
    products.append({"name": name, "price": price, "stock": stock})


def display_products():
    """Display all products currently in the inventory."""
    if not products:
        print("No products available...")
        return

    print("-------Products:--------\n")
    for product in products:
        print(product, "\n")


def search_product(name):
    """Search for a product by name and display it if found."""
    if not products:
        print("No products available...")
        return
    for product in products:
        if product["name"] == name:
            print(product)
        else:
            print("Product not found!")
