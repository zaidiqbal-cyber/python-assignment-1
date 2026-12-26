phonebook = {}

while True:
    print("\n1. Add contact")
    print("2. Search contact")
    print("3. Delete contact")
    print("4. Show all")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        number = input("Enter number: ")
        phonebook[name] = number
        print("Contact saved")

    elif choice == "2":
        name = input("Enter name: ")
        print(phonebook.get(name, "Contact not found"))

    elif choice == "3":
        name = input("Enter name: ")
        if name in phonebook:
            del phonebook[name]
            print("Contact deleted")
        else:
            print("Contact not found")

    elif choice == "4":
        if not phonebook:
            print("Phone book is empty")
        for name, number in phonebook.items():
            print(name, "-", number)

    elif choice == "5":
        print("Goodbye")
        break

    else:
        print("Invalid choice")