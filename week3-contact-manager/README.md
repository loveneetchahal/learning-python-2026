Contact Management System
Project Description
A comprehensive contact management system built with Python using dictionaries and functions. This system allows users to manage their contacts with full CRUD operations, search functionality, and data persistence.

What I Learned
Functions: Creating reusable, organized code blocks

Dictionaries: Storing and retrieving data using key-value pairs

String Methods: Advanced text manipulation and formatting

File Operations: Saving and loading data from JSON files

Input Validation: Ensuring data quality and preventing errors

Error Handling: Gracefully handling unexpected situations

Features
✓ Add new contacts with validation

✓ Search contacts by name (partial matching supported)

✓ Search contacts by phone number

✓ Update existing contact information

✓ Delete contacts with confirmation

✓ View all contacts in formatted display

✓ Save contacts to JSON file automatically

✓ Load contacts from file on startup

✓ Backup data file

✓ Export contacts to CSV format

✓ Contact statistics and analytics

✓ Phone number and email validation

✓ User-friendly menu interface

✓ Error handling for all operations

Project Structure
text
week3-contact-manager/
│── contacts_manager.py   # Main application
│── contacts_data.json    # Persistent contact storage
│── test_contacts.py      # Unit tests
│── week3_practice.py     # Hands-on practice exercises
│── README.md
│── requirements.txt
└── .gitignore
How to Run
bash
# Navigate to project folder
cd week3-contact-manager

# Install any requirements (none needed - standard library only)
pip install -r requirements.txt

# Run the program
python contacts_manager.py

# Run tests
python test_contacts.py
Data Structure
python
contacts = {
    "John Doe": {
        "phone": "1234567890",
        "email": "john@example.com",
        "address": "123 Main St",
        "group": "Friends",
        "created_at": "2026-12-09T13:00:00",
        "updated_at": "2026-12-09T13:00:00"
    }
}
Sample Menu
text
==============================
          MAIN MENU
==============================
1. Add New Contact
2. Search Contact
3. Update Contact
4. Delete Contact
5. View All Contacts
6. Export to CSV
7. View Statistics
8. Exit
9. Backup Data
==============================
Enter your choice (1-9):
Sample Output
text
Found 2 contact(s):
--------------------------------------------------
1. John Doe
   📞 Phone: 1234567890
   📧 Email: john@example.com
   📍 Address: 123 Main St
   👥 Group: Friends

2. Johnny Appleseed
   📞 Phone: 5551234567
   📍 Address: 789 Orchard Rd
   👥 Group: Family

--- CONTACT STATISTICS ---
Total Contacts: 15
Contacts by Group:
  Friends: 5 contact(s)
  Work: 7 contact(s)
  Family: 3 contact(s)
Technical Details
Data structure: a dictionary keyed by contact name; each value is a nested dictionary (phone, email, address, group, timestamps).

Validation: regular expressions strip non-digits from phone numbers (10-15 digits accepted) and check email format.

Search: case-insensitive substring matching with lower() and in; phone search matches digit fragments.

Persistence: json module with try/except for missing or corrupted files; shutil.copyfile for backups; csv.DictWriter for export.

Design: one function per operation (add_contact, search_contacts, update_contact, delete_contact, display_all), each with a docstring.

Testing Evidence
Run python test_contacts.py. 13 unit tests cover:

Phone validation (valid formats, too short/long, letters, empty, None)

Email and name validation and cleaning

Partial, case-insensitive and no-match searches; phone search

JSON save/load round trip, missing file, corrupted file

CSV export (including empty data) and backup

Statistics and group normalization

Result: Ran 13 tests ... OK

Visual Documentation
Add screenshots of the running program here (menu, adding a contact, search results, statistics), for example in a screenshots/ folder.

Challenges & Solutions
Challenge: Handling duplicate contact names. Solution: Detect duplicates on add and offer to update; when several names match, list them and let the user pick.

Challenge: Phone validation across formats. Solution: Strip non-digits with a regex, then check the length.

Challenge: Efficient partial search. Solution: Case-insensitive substring matching with lower().

Challenge: Data persistence with JSON. Solution: json module with error handling for missing or corrupted files.