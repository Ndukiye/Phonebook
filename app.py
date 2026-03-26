import json
userinput= ""

try:
    with open('contacts.json', 'r') as file:
        data = json.load(file)
except FileNotFoundError:
    with open('contacts.json', 'w') as file:
        data=[]

def add_contact(data,name, phone_number):
    new_contact = {"name": name, "number": phone_number}
    data.append(new_contact)
    with open('contacts.json', 'w') as file:
        json.dump(data, file, indent=4)
    print(f'Contact {name} saved successfully')

def view_contacts(data):
    print("All Contacts \nName, Number")
    for i in range(0,len(data)):
        print(f'{data[i]["name"]},{data[i]["number"]}')

def search_contacts(data, search_key):
    for i in range(0, len(data)):
        if search_key in data[i]["name"] :
            print(f'{i}{data[i]["name"]},{data[i]["number"]}')
            return i

def delete_contact(data,contact):
    data.pop(contact)
    with open('contacts.json',"w") as file:
        json.dump(data,file, indent=4)
    
while userinput!= "5":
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