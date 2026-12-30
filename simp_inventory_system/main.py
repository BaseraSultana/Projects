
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


def calculate_inventory_value():
    """Calculate and display the total value of the inventory."""
    if not products:
        print("No products available...")
        return
    total = 0
    for product in products:
        total += product["price"]*product["stock"]
    print("Total Inventory Value: ", total)


add_product("Laptop", 50000,  5)
add_product("Mouse", 800, 0)
add_product("Keyboard", 1500,  8)
add_product("Monitor",  12000,  3)
