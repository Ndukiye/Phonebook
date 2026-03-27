from contacts import add_contact,search_contacts,delete_contact,view_contacts

def test_contacts_length():
    data = [{"name": "Oluwa Burnaa","number": "1234",},{"name": "Terminator","number": "9900990"}]
    name = "Layi Wasabi"
    phone_number = "20072020"
    prev_len = len(data)
    add_contact(data,name,phone_number)
    assert len(data)-prev_len == 1

def test_correct_save():
    data = [{"name": "Oluwa Burnaa","number": "1234",},{"name": "Terminator","number": "9900990"}]
    name = "Layi Wasabi"
    phone_number = "20072020"
    add_contact(data,name,phone_number)
    for item in data:   
        if item["name"] == name and item["number"] == phone_number:
          assert True
          return
    assert False
           
def test_search_existing_contacts():
    data = [{"name": "Oluwa Burnaa","number": "1234",},{"name": "Terminator","number": "9900990"}]
    search_key ="Oluwa Burnaa"
    search_index = search_contacts(data,search_key)
    for i in range(0, len(data)):
        if search_key in data[i]["name"]:
            index = i
    if search_index == index: assert True
    elif search_index == "Contact not found": assert True
    else: assert False



# correct_save()