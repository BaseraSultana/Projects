# Simple Inventory System

A menu-driven command-line inventory manager written in Python. Add products, view and search the inventory, update prices and stock, delete products, and calculate the total value of the stock on hand.

## Features

- Add products with a name, price, and stock quantity
- Display all products in the inventory
- Search for a product by name (case-insensitive)
- Update a product's stock or price
- Calculate total inventory value using each product's price and stock
- Delete a product by name
- Prevent duplicate names by offering to combine stock or cancel
- Load and save inventory data in a JSON file

## Technologies Used

- Python 3
- Python standard library (`json` and `pathlib`)
- Command-line interface
- JSON file for persistent data storage

## Skills Practiced

This project practices functions, loops, conditionals, lists, dictionaries, user input, input validation, file handling, and JSON serialization.

## Requirements

- Python 3.x
- No third-party packages required

## How to Run

Open a terminal in the project folder and run:

```powershell
python main.py
```

On Windows, you can also run:

```powershell
py main.py
```

## How to Use

Choose an option from the menu by entering its number:

1. Add a product by entering its name, price, and stock quantity.
2. Display all products.
3. Search for a product by name.
4. Update a product's stock quantity.
5. Update a product's price.
6. Display the total inventory value.
7. Delete a product by name.
8. Exit.

Prices can be entered as whole numbers or decimals. Stock quantities must be whole numbers.
Product names are matched case-insensitively when searching, updating, or deleting.
If a product with the same name is added, choose whether to combine its stock or cancel the operation.

## Data Storage

The inventory is stored in `products.json` in the project folder. When the program starts, it loads the saved products. Adding, combining, updating, or deleting inventory data saves the inventory to the file, so it is available the next time the program runs.

The JSON file contains a list of product objects. Each product has a `name`, `price`, and `stock`, for example:

```json
[
    {
        "name": "Laptop",
        "price": 70000.0,
        "stock": 6
    }
]
```

If `products.json` does not exist, the program starts with an empty inventory and creates the file when inventory data is saved.

## Project Structure

```text
simp_inventory_system/
├── main.py
├── products.json
└── README.md
```

## Future Improvements

- Add automated tests for inventory operations and JSON storage

## Author

**Basera Sultana**