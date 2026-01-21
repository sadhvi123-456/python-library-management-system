from library_system.library import Library
from library_system.book import Book
from library_system.member import Member

def main():
    library = Library()

    while True:
        print("\n==== LIBRARY MANAGEMENT SYSTEM ====")
        print("1. Add Book")
        print("2. Register Member")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Search Books")
        print("6. View All Books")
        print("7. Save & Exit")
        print("0. Exit")

        choice = input("Choice: ")

        if choice == "1":
            library.add_book(Book(
                input("Title: "),
                input("Author: "),
                input("ISBN: "),
                input("Year: ")
            ))
            print("Book added")

        elif choice == "2":
            library.register_member(Member(
                input("Name: "),
                input("Member ID: ")
            ))
            print("Member registered")

        elif choice == "3":
            print(library.borrow_book(
                input("Member ID: "),
                input("ISBN: ")
            ))

        elif choice == "4":
            print(library.return_book(
                input("Member ID: "),
                input("ISBN: ")
            ))

        elif choice == "5":
            for book in library.search_books(input("Search: ")):
                print(book)

        elif choice == "6":
            for book in library.books.values():
                print(book)

        elif choice == "7":
            library.save_data()
            print("Saved successfully")
            break

        elif choice == "0":
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
