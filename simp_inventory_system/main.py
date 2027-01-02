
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
    for product in products:
        if product["name"].casefold() == name.casefold():
            print("The product name already exists.")
            print("1. Combine the stock")
            print("2. Return")
            while True:
                choice_ = input("Enter your choice: ").strip()
                try:
                    choice_ = int(choice_)
                except ValueError:
                    print("Invalid Input!")
                    continue

                if choice_ == 1:
                    product["stock"] += stock
                    return "combined"
                if choice_ == 2:
                    return "cancelled"
                print("Enter 1 or 2.")

    products.append({"name": name, "price": price, "stock": stock})
    return "added"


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
    """Update a product's stock and report whether it was found."""
    for product in products:
        if name.casefold() == product["name"].casefold():
            product["stock"] = stock
            return True
    return False


def update_price(name, price):
    """Update a product's price and report whether it was found."""
    for product in products:
        if name.casefold() == product["name"].casefold():
            product["price"] = price
            return True
    return False


def calculate_inventory_value():
    """Calculate and display the total value of the inventory."""
    if not products:
        print("No products available...")
        return
    total = 0
    for product in products:
        total += product["price"]*product["stock"]
    print("Total Inventory Value: ", total)


def delete_product(name):
    """Delete a product by name and report whether it was found."""
    for index, product in enumerate(products):
        if product["name"].casefold() == name.casefold():
            del products[index]
            return True
    return False


while True:
    print("---Welcome To Simple Inventory System!!---\n")
    main_menu = ("1. Add Product",
                 "2. Display Product",
                 "3. Search Product",
                 "4. Update Stock",
                 "5. Update Price",
                 "6. Total Inventory Value",
                 "7. Delete Product",
                 "8. Exit")
    print("\n".join(main_menu))
    choice = input("Enter Your Choice: ").strip()
    try:
        choice = int(choice)
    except ValueError:
        print("Enter a valid input.")
        continue

    if choice not in range(1, 9):
        print("Enter a number between 1 and 8.")
        continue

    if choice == 1:
        name_ = input("Enter the name of the product: ").strip()
        if not name_:
            print("Enter a product name!")
            continue
        price_ = input(f"Enter the price of the {name_}: ").strip()
        stock_ = input(f"Enter the stock of {name_}: ").strip()

        try:
            price_ = float(price_)
            stock_ = int(stock_)
        except ValueError:
            print("Please enter a valid price and stock!")
        else:
            if price_ < 0 or stock_ < 0:
                print("Input cannot be negative!")
                continue
            result = add_product(name_, price_, stock_)
            if result == "cancelled":
                continue
            save_products()
            if result == "combined":
                print("Product stock successfully combined!")
            else:
                print("Product successfully added!")
    elif choice == 2:
        display_products()
    elif choice == 3:
        name_ = input("Enter the product name to search: ").strip()
        if not name_:
            print("Enter a product name!")
            continue
        search_product(name_)
    elif choice == 4:
        name_ = input("Enter the name of the product to update: ").strip()
        if not name_:
            print("Enter a product name!")
            continue
        stock_ = input("Enter the stock to be updated: ").strip()
        try:
            stock_ = int(stock_)
        except ValueError:
            print("Please enter a valid stock quantity!")
        else:
            if update_stock(name_, stock_):
                save_products()
                print("Stock successfully updated!")
            else:
                print("Product not found!")
    elif choice == 5:
        name_ = input("Enter the name of the product to update: ").strip()
        if not name_:
            print("Enter a product name!")
            continue
        price_ = input("Enter the price to be updated: ").strip()
        try:
            price_ = float(price_)
        except ValueError:
            print("Please enter a valid price!")
        else:
            if update_price(name_, price_):
                save_products()
                print("Price updated successfully!")
            else:
                print("Product not found!")
    elif choice == 6:
        calculate_inventory_value()
    elif choice == 7:
        name_ = input("Enter the product name to delete: ").strip()
        if not name_:
            print("Enter a product name!")
            continue
        if delete_product(name_):
            save_products()
            print("Product successfully deleted!")
        else:
            print("Product not found!")
    elif choice == 8:
        print("Goodbye!")
        break
