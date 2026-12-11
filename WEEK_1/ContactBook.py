print("contactbook")
contacts = []
def contact():
    while True:
        print("1.Add")
        print("2.View")
        print("3.Search")
        print("4.Exit")
        num = int(input("Enter your choice: "))
        if num == 1:
            name = input("Enter name: ")
            phone = input("Enter phone: ")
            if phone.isdigit() and len(phone) == 10:
                contacts.append({
                    "name": name,
                    "phone": phone
                })
                print("Contact Added")
            else:
                print("Invalid phone number!")
        elif num == 2:
            if len(contacts) == 0:
                print("Contact Book is Empty")
            else:
                for person in contacts:
                    print("Name:", person["name"])
                    print("Phone:", person["phone"])
        elif num == 3:
            name = input("Enter name to search: ")
            found = False
            for person in contacts:
                if person["name"].lower() == name.lower():
                    print("Name:", person["name"])
                    print("Phone:", person["phone"])
                    found = True
            if not found:
                print("User not there in Contacts")
        elif num == 4:
            print("Exiting...")
            break
        else:
            print("Invalid Choice!")
contact()