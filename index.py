users = {
    "username": {
        "password": "1234",
        "contacts": {
            "Rahul": "9876543210",
            "Aman": "9123456789"
        }
    }
}
users = {}

def register():
    username = input("Enter username: ")
    if username in users:
        print("User already exists!\n")
        return

    password = input("Enter password: ")
    users[username] = {
        "password": password,
        "contacts": {}
    }
    print("Registration successful!\n")


def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in users and users[username]["password"] == password:
        print("Login successful!\n")
        phonebook_menu(username)
    else:
        print("Invalid username or password!\n")


def phonebook_menu(username):
    while True:
        print("📞 Phone Book Menu")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. View Specific Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact(username)
        elif choice == "2":
            view_all_contacts(username)
        elif choice == "3":
            view_contact(username)
        elif choice == "4":
            update_contact(username)
        elif choice == "5":
            delete_contact(username)
        elif choice == "6":
            print("Logged out successfully!\n")
            break
        else:
            print("Invalid choice!\n")


def add_contact(username):
    name = input("Enter contact name: ")
    number = input("Enter contact number: ")
    users[username]["contacts"][name] = number
    print("Contact added successfully!\n")


def view_all_contacts(username):
    contacts = users[username]["contacts"]
    if not contacts:
        print("No contacts found!\n")
        return

    for name, number in contacts.items():
        print(f"{name} : {number}")
    print()


def view_contact(username):
    name = input("Enter contact name: ")
    contacts = users[username]["contacts"]

    if name in contacts:
        print(f"{name} : {contacts[name]}\n")
    else:
        print("Contact not found!\n")


def update_contact(username):
    name = input("Enter contact name to update: ")
    contacts = users[username]["contacts"]

    if name in contacts:
        new_number = input("Enter new number: ")
        contacts[name] = new_number
        print("Contact updated successfully!\n")
    else:
        print("Contact not found!\n")


def delete_contact(username):
    name = input("Enter contact name to delete: ")
    contacts = users[username]["contacts"]

    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully!\n")
    else:
        print("Contact not found!\n")


# Main Program
while True:
    print("🔐 Digital Phone Book")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        register()
    elif choice == "2":
        login()
    elif choice == "3":
        print("Thank you for using Digital Phone Book 📞")
        break
    else:
        print("Invalid choice!\n")
