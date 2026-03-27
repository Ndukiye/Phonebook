import json 

try:
    with open('contacts.json', 'r') as file:
        data = json.load(file)
except FileNotFoundError:
    with open('contacts.json', 'w') as file:
        data=[]


def save_contacts(data):
    with open('contacts.json', 'w') as file:
        json.dump(data, file, indent=4)