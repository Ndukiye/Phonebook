from contacts import add_contact,view_contacts,search_contacts,delete_contact
from storage import data
userinput= ""



while True:
    userinput = input("\nPhonebook\nAdd contact 1\nView all contacts 2\nSearch contact by name 3\nDelete Contact 4\nQuit 5\n")  
    match userinput:
     case "1":
        name = input("Enter name: ")
        phone_number = input("Enter number: ")
        add_contact(data,name,phone_number)
     case "2":
        view_contacts(data)
     case "3":
        search_key = input("Enter name to search for: ")
        search_contacts(data, search_key)
     case "4":
            name = input("Enter name of contact to delete: ")
            contact = search_contacts(data, name)
            delete_contact(data, contact)
     case "5":
            break