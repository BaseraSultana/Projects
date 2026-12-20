"""A simple contact book for storing and managing phone contacts."""

import filehandler

contacts = {}


def add(name, phone_number, email):
    """Add a new contact to the contact book."""
    contacts[name] = {"phone": phone_number, "email": email, }
    print(f"Contact '{name}' added successfully.")


def save_contacts(contact_data=None):
    """Save the contacts to a file."""
    if contact_data is None:
        contact_data = filehandler.load_contacts()
        if not contact_data:
            print("No contacts to save.")

    with open("contacts.txt", "w", encoding="utf-8") as file:
        for name, phone_number, email in contact_data.items():
            file.write(f"{name}:{phone_number},{email}\n")


def view():
    with open("")
