# name-Shourya Yadav
# project-library inventory & borrowing system
# course-Problem Solving with Python

# Task 1 – Header
print("=" * 30)
print("WELCOME TO THE LIBRARY")
print("INVENTORY & BORROW SYSTEM")
print("=" * 30)
print("Manage books, search title, borrow and return books")
print("=" * 30)

books = {}
borrowed = {}

while True:
    print("\nLibrary Menu")
    print("1 - Add Book")
    print("2 - View Books")
    print("3 - Search Book")
    print("4 - Borrow Book")
    print("5 - Return Book")
    print("6 - Exit")

    choice = input("Enter your choice: ")

    # Task 2 – Add Book
    if choice == "1":
        print("\n--- Adding New Book ---")
        book_id = input("Enter book ID: ")

        if book_id in books:
            print("Book ID already exists!")
            continue

        title = input("Enter book title: ")
        author = input("Enter author's name: ")

        try:
            copies = int(input("Enter number of copies to add: "))
            if copies < 1:
                print("Copies must be at least 1.")
                continue
        except ValueError:
            print("Invalid number. Book not added.")
            continue

        books[book_id] = {"title": title, "author": author, "copies": copies}
        print("Book added successfully!")

    # Task 3 – View Books
    elif choice == "2":
        print("\n--- Library Book List ---")
        if not books:
            print("No books available at the moment.")
        else:
            print(f"{'ID':<10}{'TITLE':<25}{'AUTHOR':<20}{'COPIES':<10}")
            for book_id, info in books.items():
                print(f"{book_id:<10}{info['title']:<25}{info['author']:<20}{info['copies']}")

    # Task 3 – Search Book
    elif choice == "3":
        print("\n--- Book Search ---")
        print("1 - Search by Book ID")
        print("2 - Search by Book Title")

        search_choice = input("Enter search choice: ")

        if search_choice == "1":
            book_id = input("Enter book ID: ")
            if book_id in books:
                info = books[book_id]
                print(f"Found: {info['title']} by {info['author']} (Copies: {info['copies']})")
            else:
                print("Book not found.")

        elif search_choice == "2":
            title = input("Enter book title: ").lower()
            found = False
            for info in books.values():
                if title in info['title'].lower():
                    print(f"{info['title']} by {info['author']} (Copies: {info['copies']})")
                    found = True
            if not found:
                print("Book not found.")

    # Task 4 – Borrow Book
    elif choice == "4":
        print("\n--- Borrow Book ---")
        student = input("Enter student's name: ")

        if student in borrowed:
            print("This student has already borrowed a book.")
            continue

        book_id = input("Enter book ID to borrow: ")

        if book_id in books:
            if books[book_id]["copies"] > 0:
                books[book_id]["copies"] -= 1
                borrowed[student] = book_id
                print("Book issued successfully!")
            else:
                print("This book is currently not available.")
        else:
            print("Invalid book ID.")

    # Task 5 – Return Book
    elif choice == "5":
        print("\n--- Returning Books ---")
        student = input("Enter student's name: ")

        if student in borrowed:
            book_id = borrowed[student]
            books[book_id]["copies"] += 1
            del borrowed[student]
            print("Book return accepted.")

            borrowed_list = [f"{s} -> {b}" for s, b in borrowed.items()]
            print("Currently borrowed books:", borrowed_list)

        else:
            print("This student has not borrowed any book.")

    # Task 6 – Exit
    elif choice == "6":
        print("Exiting the program... Goodbye! 👋")
        break

    else:
        print("Invalid choice. Please enter a number between 1–6.")
        