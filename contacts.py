from storage import save_contacts


def add_contact(data,name, phone_number):
    new_contact = {"name": name, "number": phone_number}
    data.append(new_contact)
    save_contacts(data)
    print(f'Contact {name} saved successfully')

def view_contacts(data):
    print("All Contacts \nName, Number")
    for i in range(0,len(data)):
        print(f'{data[i]["name"]},{data[i]["number"]}')

def search_contacts(data, search_key):
    for i in range(0, len(data)):
        if search_key in data[i]["name"]:
            print(f'{data[i]["name"]},{data[i]["number"]}')
            return i
        else: return "Contact not found"
        
def delete_contact(data,contact):
    data.pop(contact)
    save_contacts(data)


