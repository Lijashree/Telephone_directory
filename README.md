# Telephone Directory Management System

A simple Python-based Telephone Directory Management System that allows users to manage contact details using Python dictionaries and JSON file handling.

The application provides a menu-driven interface to add, delete, search, and display contacts alphabetically. It also supports saving contacts permanently in a JSON file and loading them whenever the application starts.

## Features

- **Add Contact:** Add a new contact with a name and phone number.
- **Delete Contact:** Remove an existing contact from the directory.
- **Search by Name:** Find a phone number using a person's name.
- **Search by Number:** Find a person's name using their phone number.
- **List Contacts:** Display all contacts in alphabetical order (A–Z).
- **Save Contacts:** Store contact details in a JSON file.
- **Load Contacts:** Retrieve previously saved contacts from the JSON file.
- **Menu-Driven Interface:** Easy-to-use main menu with separate submenus.

## Technologies Used

- **Programming Language:** Python
- **Data Structure:** Dictionary
- **File Storage:** JSON
- **Modules:** `json`, `os`

## Project Structure

```text
Telephone_Directory/
│
├── directory.py
├── contacts.json
└── README.md
```

Note: `contacts.json` is automatically created when contacts are saved for the first time.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the Project Folder

```bash
cd Telephone_Directory
```

### 3. Run the Application

```bash
python directory.py
```

For Windows, you can also use:

```bash
py directory.py
```

No external packages are required.

## 📋 Main Menu

```text
===== TELEPHONE DIRECTORY =====

1. Contact Menu
2. Search Menu
3. File Menu
4. Exit

Enter Choice:
```

### Contact Menu

```text
----- CONTACT MENU -----

1. Add Contact
2. Delete Contact
3. List Contacts A-Z
4. Back to Main Menu
```

### Search Menu

```text
----- SEARCH MENU -----

1. Search by Name
2. Search by Number
3. Back to Main Menu
```

### File Menu

```text
----- FILE MENU -----

1. Save Contacts
2. Load Contacts
3. Back to Main Menu
```

## Data Storage and File Handling

The project uses a Python dictionary to store contact information during program execution.

Example:

```python
contacts = {
    "Arun": "9876543210",
    "Bala": "9876543211",
    "Priya": "9876543212"
}
```

Contact details are stored permanently in a JSON file named `contacts.json`.

Saving Data:

The `json.dump()` function writes dictionary data into the JSON file.

```python
json.dump(contacts, file, indent=4)
```

Loading Data:

The `json.load()` function reads the JSON file and converts its contents back into a Python dictionary.

```python
contacts = json.load(file)
```

The application automatically attempts to load previously saved contacts when it starts and saves the latest contacts when the user exits.

## Python Concepts Covered

- Dictionaries and key-value pairs
- Functions and modular programming
- Conditional statements (`if-elif-else`)
- Loops (`while` and `for`)
- Dictionary operations (insertion and deletion)
- Sorting using `sorted()`
- File handling (`open()`)
- JSON serialization and deserialization
- Exception handling
- Built-in modules (`json` and `os`)

## Time Complexity

| Operation         | Time Complexity |
| ----------------- | --------------- |
| Add Contact       | O(n)            |
| Delete Contact    | O(n)            |
| Search by Name    | O(n)            |
| Search by Number  | O(n)            |
| List Contacts A–Z | O(n log n)      |

*Note: Duplicate checking and searching are linear in this implementation.*

## Future Enhancements

- Update existing contact details.
- Support multiple contacts with the same name.
- Add partial-name search.
- Implement input validation for phone numbers.
- Add a graphical user interface (GUI).
- Improve search efficiency using additional data structures.

## Author

Lijashree

## License

This project is created for educational and learning purposes.
