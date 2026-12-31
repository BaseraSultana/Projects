
import json
from pathlib import Path

JSON_FILE = Path(__file__).with_name("products.json")


def load_products():
    """Load the inventory from the JSON file."""
    if JSON_FILE.exists():
        with JSON_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    return []


def save_products():
    """Save the current inventory to the JSON file."""
    with JSON_FILE.open("w", encoding="utf-8") as file:
        json.dump(products, file, indent=4)


products = load_products()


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
        if (product["name"]).casefold() == name.casefold():
            print(product)
            return
    print("Product not found!")


def update_stock(name, stock):
    """Update the stock quantity for a product by name."""
    if not products:
        print("No products available...")
        return
    for product in products:
        if name.casefold() == product["name"].casefold():
            product["stock"] = stock
            return
    print("Product not found!")


def update_price(name, price):
    """Update the price for a product by name."""
    if not products:
        print("No products available...")
        return
    for product in products:
        if name.casefold() == product["name"].casefold():
            product["price"] = price
            return
    print("Product not found!")


def calculate_inventory_value():
    """Calculate and display the total value of the inventory."""
    if not products:
        print("No products available...")
        return
    total = 0
    for product in products:
        total += product["price"]*product["stock"]
    print("Total Inventory Value: ", total)

# Create a program that stores products in a list of dictionaries.


# Your program should have these functions:
# Function	Responsibility
# add_product()	Add a new product
# display_products()	Display all products
# search_product()	Find a product by name
# update_stock()	Change available stock
# calculate_inventory_value()	Calculate total inventory value
# You don't have to complete this today. Focus on understanding how the functions interact.
while True:
    print("---Welcome To Simple Inventory System!!---\n")
    main_menu = ("1. Add Product",
                 "2. Display Product",
                 "3. Search Product",
                 "4. Update Stock",
                 "5. Update Price",
                 "6. Total Inventory Value",
                 "7. Exit")
    print("\n".join(main_menu))
    choice = input("Enter Your Choice: ").strip()
    try:
        choice = int(choice)
    except ValueError:
        print("Enter a valid input.")
    if choice not in "1,2,3,4,5,6,7":
        print("Enter a number between 1 and 7.")
    if choice == "1":
        name_ = input("Enter the name of the product: ").strip()
        price_ = input(f"Enter the price of the {name_}: ").strip()
        stock_ = input(f"Enter the stock of {name_}: ").strip()
        if not name_:
            print("Enter a product name!")
        else:
            add_product(name_, price_, stock_)
            print("Product successfully added!")
    elif choice == "2":
        display_products()
    elif choice == "3":
        name_ = input("Enter the product name to search: ").strip()
        search_product(name_)
    elif choice == "4":
        name_ = input("Enter the name of the product to update: ").strip()

        # add_product("Laptop", 50000,  5)
        # add_product("Mouse", 800, 0)
        # add_product("Keyboard", 1500,  8)
        # add_product("Monitor",  12000,  3)
