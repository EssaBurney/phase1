users = []
counter = 1

# ----------- Functions ----------------
def add_user():
    global counter
    name = input("Enter name: ")
    email = input("Enter email: ")

    user = {
        "id": counter,
        "name": name,
        "email": email
    }

    users.append(user)
    counter += 1
    print("User Added Successfully!")

def show_users():
    if not users:
        print("No users found")
    for u in users:
        print(f"ID: {u['id']}, Name: {u['name']}, Email: {u['email']}")

def update_user():
    uid = int(input("Enter ID of user to update: "))
    for u in users:
        if u["id"] == uid:
            u["name"] = input("Enter new name: ")
            u["email"] = input("Enter new email: ")
            print("User Updated Successfully!")
            return
    print("User not found")

def delete_user():
    uid = int(input("Enter ID of user to delete: "))
    for u in users:
        if u["id"] == uid:
            users.remove(u)
            print("User Deleted Successfully!")
            return
    print("User not found")

def search_user():
    key = input("Enter name to search: ")
    found = False
    for u in users:
        if key.lower() in u["name"].lower():
            print(f"ID: {u['id']}, Name: {u['name']}, Email: {u['email']}")
            found = True
    if not found:
        print("No user found with this name")


while True:
    # ← Yahan total users show kar rahe hain
    print(f"\nTotal Users: {len(users)}")

    print("1. Add User")
    print("2. Show Users")
    print("3. Update User")
    print("4. Delete User")
    print("5. Search User")
    print("6. Exit")
    
    choice = input("Choose: ")

    if choice == "1":
        add_user()
    elif choice == "2":
        show_users()
    elif choice == "3":
        update_user()
    elif choice == "4":
        delete_user()
    elif choice == "5":
        search_user()
    elif choice == "6":
        print("Bye Bye")
        break
    else:
        print("Invalid Choice")