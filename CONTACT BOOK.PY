contacts = []

while True:
    print("\n1. Add  2. View  3. Search  4. Update  5. Delete  6. Exit")
    choice = input("Choose: ")
    if choice == '1':
        name = input("Name: ")
        phone = input("Phone: ")
        email = input("Email: ")
        address = input("Address: ")
        contacts.append({"name": name, "phone": phone, "email": email, "address": address})
        print("Added.")
    elif choice == '2':
        for c in contacts:
            print(f"{c['name']}: {c['phone']}, {c['email']}")
    elif choice == '3':
        term = input("Search by name/phone: ").lower()
        for c in contacts:
            if term in c['name'].lower() or term in c['phone']:
                print(c)
    elif choice == '4':
        idx = int(input("Contact number (from view): ")) - 1
        if 0 <= idx < len(contacts):
            contacts[idx]['phone'] = input("New phone: ")
            contacts[idx]['email'] = input("New email: ")
            contacts[idx]['address'] = input("New address: ")
            print("Updated.")
    elif choice == '5':
        idx = int(input("Contact number: ")) - 1
        if 0 <= idx < len(contacts):
            contacts.pop(idx)
            print("Deleted.")
    elif choice == '6':
        break
