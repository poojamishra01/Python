"""
 Challenge: CLI Contact Book (CSV-Powered)

Create a terminal-based contact book tool that stores and manages contacts using a CSV file.

Your program should:
1. Ask the user to choose one of the following options:
   - Add a new contact
   - View all contacts
   - Search for a contact by name
   - Exit
2. Store contacts in a file called `contacts.csv` with columns:
   - Name
   - Phone
   - Email
3. If the file doesn't exist, create it automatically.
4. Keep the interface clean and clear.

Example:
Add Contact
View All Contacts
Search Contact
Exit

Bonus:
- Format the contact list in a table-like view
- Allow partial match search
- Prevent duplicate names from being added
"""
import os
import csv

FILENAME = "contacts.csv"
if not os.path.exists(FILENAME):
    with open(FILENAME, "w",newline="",encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Name","Contact","Mail","Website"])




def add_contact():
    name = input("Enter name: ").strip()
    contact = input("Enter contact number: ").strip()
    mail = input("Enter mail id: ").strip()
    website = input("Enter website: ").strip()

    with open(FILENAME,"r",encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["Name"].lower() == name.lower():
                print("Contact already exist")
                return
        
    with open(FILENAME,"a",encoding="utf-8", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow([name,contact,mail,website])
        print("contact added successfully !")
    print()


def view_contacts():
    with open(FILENAME,'r', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        rows = list(reader)

        if len(rows) < 1:
            print("File is empty")
            return
        
        print("Contacts are : ")
        for row in rows[1:]:
            print(f"{row[0]} || {row[1]} || {row[2]} || {row[3]}")
    print()

def search_by_name():
    name = input("Enter the name that you wanna search: ").strip().lower()
    found = False
    with open(FILENAME, 'r' ,encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            if row['Name'].lower() == name:
                print("Found in the contacts list.")
                print(f"{row['Name']} || {row['Contact']} || {row['Mail']} || {row['Website']}")
                found = True
                break
        if not found:
            print("Contact not found in the file!")
    print()
        




    
def main():
    while True:

        print("Options: ")
        print("1.- Add a new contact")
        print("2.- View all contacts")
        print("3.- Search for a contact by name")
        print("4.- Exit")

        choice = input("Choose of the obove options(1-5): ").strip()
        if choice == '1':
            add_contact()

        elif choice == '2':
            view_contacts()

        elif choice == '3':
            search_by_name()

        elif choice == '4':
            print("Stopping the app ! Thank you , Bye. ...")
            break

        else:
            print("Enter a valid input (1-4)!!")

if __name__ == "__main__":
    main()


