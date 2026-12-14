"""A simple contact book for storing and managing phone contacts."""

contacts = {}


def add(name, phone_number):
    """Add a new contact to the contact book."""
    contacts[name] = phone_number
    print(f"Contact '{name}' added successfully.")


def
