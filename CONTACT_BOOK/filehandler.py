def save_contacts(contacts=None):
    """Save the contacts to a file."""
    if contacts is None:
        import main

        contacts = main.contacts

    with open("contacts.txt", "w", encoding="utf-8") as file:
        for name, phone_number in contacts.items():
            file.write(f"{name}:{phone_number}\n")
# 1
# 2
# 3
# 4
# 5
