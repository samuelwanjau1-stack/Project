# --- DATA STRUCTURES ---
# 1. Dictionary for Users (The "Parent" in the relationship)
users = {
    1: {"name": "Samuel", "membership": "Gold"},
    2: {"name": "Jane", "membership": "Silver"}
}

# 2. List for Books (The "Child" - Relationship via 'borrowed_by')
books = [
    {"id": 501, "title": "Python Basics", "borrowed_by": 1},
    {"id": 502, "title": "Business 101", "borrowed_by": 2},
    {"id": 503, "title": "Data Science", "borrowed_by": None}
]

def main():
    # Accessing the global variable at the start of the function
    global books 
    
    while True:
        print("\n=== 📚 LIBRARY MANAGEMENT SYSTEM ===")
        print("1. Add User (Create)       5. View All Books (Read)")
        print("2. Update User (Update)    6. Remove Book (Delete)")
        print("3. Add New Book (Create)   7. Search Book (Read)")
        print("4. View All Users (Read)   8. Assign Book to User (Update/Relationship)")
        print("0. Exit")
        
        choice = input("\nSelect Option: ")

        # --- OPERATION 1: Create User (Dictionary Assignment) ---
        if choice == '1':
            try:
                uid = int(input("New User ID (Number): "))
                name = input("Name: ")
                users[uid] = {"name": name, "membership": "Standard"}
                print(f"User {name} added successfully.")
            except ValueError:
                print("Invalid ID. Please enter a number.")

        # --- OPERATION 2: Update User (Dictionary .update method) ---
        elif choice == '2':
            uid = int(input("User ID to update: "))
            if uid in users:
                new_mem = input("New Membership Level (Gold/Silver/Standard): ")
                users[uid].update({"membership": new_mem})
                print(f"User {uid} updated to {new_mem}.")
            else:
                print("User not found.")

        # --- OPERATION 3: Create Book (List .append method) ---
        elif choice == '3':
            bid = int(input("New Book ID: "))
            title = input("Book Title: ")
            books.append({"id": bid, "title": title, "borrowed_by": None})
            print(f"'{title}' added to catalog.")

        # --- OPERATION 4: Read All Users (Dictionary .items method) ---
        elif choice == '4':
            print("\nID | Name | Membership")
            print("-" * 25)
            for uid, info in users.items():
                print(f"{uid} | {info['name']} | {info['membership']}")

        # --- OPERATION 5: Read All Books (List Iteration) ---
        elif choice == '5':
            print("\nID | Title | Borrowed By (User ID)")
            print("-" * 35)
            for b in books:
                borrower = b['borrowed_by'] if b['borrowed_by'] else "Available"
                print(f"{b['id']} | {b['title']} | {borrower}")

        # --- OPERATION 6: Delete Book (List Comprehension/Filter) ---
        elif choice == '6':
            bid = int(input("Book ID to remove: "))
            # We filter the list to keep everything EXCEPT the ID we want to delete
            initial_count = len(books)
            books = [b for b in books if b['id'] != bid]
            if len(books) < initial_count:
                print(f"Book {bid} deleted.")
            else:
                print("Book ID not found.")

        # --- OPERATION 7: Search Book (Read with Logic) ---
        elif choice == '7':
            search_term = input("Enter book title to search: ").lower()
            results = [b for b in books if search_term in b['title'].lower()]
            if results:
                print("\nSearch Results:")
                for r in results:
                    print(f"- {r['title']} (ID: {r['id']})")
            else:
                print("No books match that title.")

        # --- OPERATION 8: Assign Book (Relationship Link) ---
        elif choice == '8':
            bid = int(input("Book ID: "))
            uid = int(input("User ID to borrow: "))
            if uid in users:
                found = False
                for b in books:
                    if b['id'] == bid:
                        b['borrowed_by'] = uid
                        print(f"Book '{b['title']}' is now linked to {users[uid]['name']}.")
                        found = True
                        break
                if not found:
                    print("Book ID not found.")
            else:
                print("User ID does not exist. Create the user first!")

        elif choice == '0':
            print("Exiting System. Goodbye!")
            break
        
        else:
            print("Invalid choice. Please select 0-8.")

if __name__ == "__main__":
    main()