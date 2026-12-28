
import json
import os

# 1. Create dictionaries
name_to_number = {}
number_to_name = {}

FILE_NAME = "contacts.json"


# 2. Add Contact
def add_contact():
    name = input("Enter Name: ").strip()
    number = input("Enter Phone Number: ").strip()

    if name == "" or number == "":
        print("Name and number cannot be empty!")
        return

    if name in name_to_number or number in number_to_name:
        print("Contact already exists!")
        return

    name_to_number[name] = number
    number_to_name[number] = name

    print("Contact added successfully!")


# 3. Delete Contact
def delete_contact():
    name = input("Enter Name to Delete: ").strip()

    if name in name_to_number:
        number = name_to_number[name]

        del name_to_number[name]
        del number_to_name[number]

        print("Contact deleted successfully!")
    else:
        print("Contact not found!")


# 4. List Contacts in Alphabetical Order
def list_contacts():
    if not name_to_number:
        print("Directory is empty!")
        return

    print("\n--- Contact List (A-Z) ---")

    for name in sorted(name_to_number):
        print(name, ":", name_to_number[name])


# 5. Search by Name
def search_by_name():
    name = input("Enter Name to Search: ").strip()

    if name in name_to_number:
        print("Phone Number:", name_to_number[name])
    else:
        print("Contact not found!")


# 6. Search by Number
def search_by_number():
    number = input("Enter Number to Search: ").strip()

    if number in number_to_name:
        print("Contact Name:", number_to_name[number])
    else:
        print("Contact not found!")


# 7. Save Contacts to JSON File
def save_contacts():
    with open(FILE_NAME, "w") as file:
        json.dump(name_to_number, file, indent=4)

    print("Contacts saved successfully!")


# 8. Load Contacts from JSON File
def load_contacts():
    global name_to_number, number_to_name

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            name_to_number = json.load(file)

        number_to_name = {
            number: name
            for name, number in name_to_number.items()
        }

        print("Contacts loaded successfully!")
    else:
        print("No saved contacts found!")


# 9. Contact Submenu
def contact_menu():
    while True:
        print("\n--- CONTACT MENU ---")
        print("1. Add Contact")
        print("2. Delete Contact")
        print("3. List Contacts A-Z")
        print("4. Back to Main Menu")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            delete_contact()
        elif choice == "3":
            list_contacts()
        elif choice == "4":
            break
        else:
            print("Invalid Choice!")


# 10. Search Submenu
def search_menu():
    while True:
        print("\n--- SEARCH MENU ---")
        print("1. Search by Name")
        print("2. Search by Number")
        print("3. Back to Main Menu")

        choice = input("Enter Choice: ")

        if choice == "1":
            search_by_name()
        elif choice == "2":
            search_by_number()
        elif choice == "3":
            break
        else:
            print("Invalid Choice!")


# 11. File Submenu
def file_menu():
    while True:
        print("\n--- FILE MENU ---")
        print("1. Save Contacts")
        print("2. Load Contacts")
        print("3. Back to Main Menu")

        choice = input("Enter Choice: ")

        if choice == "1":
            save_contacts()
        elif choice == "2":
            load_contacts()
        elif choice == "3":
            break
        else:
            print("Invalid Choice!")


# 12. Main Menu
def main_menu():
    load_contacts()

    while True:
        print("\n===== TELEPHONE DIRECTORY =====")
        print("1. Contact Menu")
        print("2. Search Menu")
        print("3. File Menu")
        print("4. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            contact_menu()
        elif choice == "2":
            search_menu()
        elif choice == "3":
            file_menu()
        elif choice == "4":
            save_contacts()
            print("Thank you! Exiting Directory.")
            break
        else:
            print("Invalid Choice!")


# 13. Start Application
main_menu()
