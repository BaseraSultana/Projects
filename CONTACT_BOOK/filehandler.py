def save_contacts(contacts=None):
    """Save the contacts to a file."""
    if contacts is None:
        import main

        contacts = main.contacts

    with open("contacts.txt", "w", encoding="utf-8") as file:
        for name, phone_number in contacts.items():
            file.write(f"{name}:{phone_number}\n")


def load_contacts():
    """Load the contacts from a file."""
    contacts = {}
    try:
        with open("contacts.txt", "r", encoding="utf-8") as file:
            for line in file:
                name, phone_number = line.strip().split(":")
                contacts[name] = phone_number
                except FileNotFoundError:
                    print(
                        "No contacts found in the file. Starting with an empty contact book.")
    return contacts
