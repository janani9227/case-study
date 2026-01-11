# Library Management System - Version 1

books = []

def add_book(title):
    books.append(title)
    print(f"Book '{title}' added successfully!")

def show_books():
    if not books:
        print("No books available.")
    else:
        print("\nAvailable Books:")
        for i, book in enumerate(books, start=1):
            print(f"{i}. {book}")

while True:
    print("\n--- Library Management System ---")
    print("1. Add Book")
    print("2. Show Books")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        title = input("Enter book title: ")
        add_book(title)
    elif choice == "2":
        show_books()
    elif choice == "3":
        print("Exiting Library System...")
        break
    else:
        print("Invalid choice. Try again.")
        
