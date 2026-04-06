#variables
contacts = []

#functions
def add_contact(contacts, name, phone):
    contacts.append({"name": name.lower(), "phone": phone})
    print(f"Contact {name} added successfully.")
    
def view_contacts(contacts):
    if not contacts:
        print(" you have no contacts ,i can be your first contact :)")
    else:
        print("contacts:")
        for contact in contacts:
            print(f"Name:{contact['name']} , Phone:{contact['phone']}")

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
            return
    print(f"contact {name} not found.")

def show_menu():
    print("enter the operation you want to perform")
    print("1 for adding a contact")
    print("2 for viewing contacts")
    print("3 for modifying a contact")
    print("4 for deleting a contact")
    print("5 for exit")
    print("your choice: ",end="")
    choice=int(input())
    return choice

## main
print("welcome to the simplest contact manager ever!")
print("-----------------------------------")
while True:
    choice=show_menu()
    match choice:
        case 5:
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
            print("enter the name of the contact you want to modify")
            name=input("name: ")
            print("now enter the new phone number")
            new_phone=input("new phone: ")
            modify_contact(contacts,name,new_phone)
        case 4:
            print("enter the name of the contact you want to delete")
            name=input("name: ")
            delete_contact(contacts,name)
        case _:
            print("invalid choice you dumbass!")

print("thanks for using my contact manager! be sure to come back ")