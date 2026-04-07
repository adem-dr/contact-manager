#variables
contacts = [
    {"name": "adem", "phone": "0550123456"},
    {"name": "ali", "phone": "0660987654"},
    {"name": "sarah", "phone": "0770456123"},
    {"name": "amine", "phone": "0550789456"},
    {"name": "lina", "phone": "0660123987"},
    {"name": "yasmine", "phone": "0770896543"},
    {"name": "karim", "phone": "0550111222"},
    {"name": "nora", "phone": "0660333444"}
]

#functions
def add_contact(contacts, name, phone):
    for contact in contacts:
        if name.lower() ==contact['name']:
            print(f"Contact {name} already exists.")
            return
    contacts.append({"name": name.lower(), "phone": phone})
    print(f"Contact {name} added successfully.")

def view_contacts(contacts):
    if not contacts:
        print("you have no contacts ,i can be your first contact :)")
    else:
        print("contacts:")
        for contact in contacts:
            print(f"{contact['name']} →  {contact['phone']}")
        print(f"total contacts : {len(contacts)}")

def search_contact(contacts,name):
    matches=[]
    for contact in contacts:
        if contact['name'].startswith(name.lower()):
            matches.append(contact)

    if matches:
        print("matching ", end="")
        view_contacts(matches)
    else:
        print(f"contact {name} not found.")

def modify_contact(contacts, name, new_phone):
    for contact in contacts:
        if contact['name'] == name.lower():
            contact['phone']=new_phone
            print(f"Contact {name} modified successfully.")
            return
    print(f"contact {name} not found.")

def delete_contact(contacts,name):
    for contact in contacts:
        if contact['name']==name.lower():
            contacts.remove(contact)
            print(f"contact {name} has been deleted successfully.")
            flag=False
            return
    print(f"contact {name} not found.")

def show_menu():
    print("enter the operation you want to perform")
    print("1 for adding a contact")
    print("2 for viewing contacts")
    print("3 for searching for a contact")
    print("4 for modifying a contact")
    print("5 for deleting a contact")
    print("6 for exit")
    print("your choice: ",end="")
    choice=int(input())
    return choice

## main
print("welcome to the simplest contact manager ever!")
print("-----------------------------------")
while True:
    choice=show_menu()
    match choice:
        case 6:
            print("goodbye!")
            break
        case 1:
            print("enter the name of your contact ")
            name=input("name:")
            print("now enter the phone number , and dont mess it up !")
            phone=input("phone:")
            add_contact(contacts,name,phone)
        case 2:
            view_contacts(contacts)
        case 3:
            print("enter the name of the contact you want to search for ")
            name=input("name: ")
            search_contact(contacts,name)
        case 4:
            print("enter the name of the contact you want to modify")
            name=input("name: ")
            print("now enter the new phone number")
            new_phone=input("new phone: ")
            modify_contact(contacts,name,new_phone)
        case 5:
            print("enter the name of the contact you want to delete")
            name=input("name: ")
            delete_contact(contacts,name)
        case _:
            print("invalid choice!")

print("thanks for using my contact manager! be sure to come back ")
