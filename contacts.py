contacts = [] # list

# create an add contact function to add new contacts to the list
# each contact should be a dictionary with a name and an email property

def add_contact(name, email):
     contacts.append((name, email))
     
     return

#challenge - create a list_ contacts  fucntion to print out all contacts
#each contact should be printed with a name and email and on a new line 
# if  there are no contacts yet, print out  a "no contacts yet" message

def list_contacts():
    if len(contacts) > True:
     for contact in contacts:
        name, email =contact
        print(f"{contact}  '\n'")
    else:
        print("no contacts yet")     
    return

def main():
    while True:
        print("Press 1 to add a contact and press 2 to  list contact and any other key to exit")
        choice = input("Your choice : ")
        if choice == "1":
            print("You chose option 1")
            name=input("Enter name :")
            email=input("Enter email")
            add_contact(name, email)
            continue
        elif choice == "2":
            print("You chose option 2")
            list_contacts()
            continue 
        else:
            print("Wrong choice")
            break

if __name__=='__main__':
    main()


