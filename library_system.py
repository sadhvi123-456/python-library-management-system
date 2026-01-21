import json
from datetime import datetime, timedelta
import os

# -------------------- BOOK CLASS --------------------
class Book:
    def __init__(self, title, author, isbn, year=None):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.year = year
        self.available = True
        self.borrowed_by = None
        self.due_date = None

    def check_out(self, member_id, loan_days=14):
        if not self.available:
            return False, "Book already borrowed"
        self.available = False
        self.borrowed_by = member_id
        self.due_date = (datetime.now() + timedelta(days=loan_days)).strftime("%Y-%m-%d")
        return True, f"Book borrowed successfully. Due date: {self.due_date}"

    def return_book(self):
        self.available = True
        self.borrowed_by = None
        self.due_date = None

    def is_overdue(self):
        if self.due_date and not self.available:
            return datetime.now() > datetime.strptime(self.due_date, "%Y-%m-%d")
        return False

    def to_dict(self):
        return self.__dict__

    @classmethod
    def from_dict(cls, data):
        book = cls(data["title"], data["author"], data["isbn"], data.get("year"))
        book.available = data["available"]
        book.borrowed_by = data["borrowed_by"]
        book.due_date = data["due_date"]
        return book

    def __str__(self):
        status = "Available" if self.available else f"Borrowed (Due: {self.due_date})"
        return f"{self.title} | {self.author} | ISBN: {self.isbn} | {status}"


# -------------------- MEMBER CLASS --------------------
class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []
        self.max_books = 5

    def can_borrow(self):
        return len(self.borrowed_books) < self.max_books

    def borrow_book(self, isbn):
        self.borrowed_books.append(isbn)

    def return_book(self, isbn):
        if isbn in self.borrowed_books:
            self.borrowed_books.remove(isbn)

    def to_dict(self):
        return self.__dict__

    @classmethod
    def from_dict(cls, data):
        member = cls(data["name"], data["member_id"])
        member.borrowed_books = data["borrowed_books"]
        member.max_books = data["max_books"]
        return member


# -------------------- LIBRARY CLASS --------------------
class Library:
    def __init__(self):
        self.books = {}
        self.members = {}
        self.load_data()

    def add_book(self, book):
        self.books[book.isbn] = book

    def register_member(self, member):
        self.members[member.member_id] = member

    def borrow_book(self, member_id, isbn):
        member = self.members.get(member_id)
        book = self.books.get(isbn)

        if not member or not book:
            return "Member or Book not found"

        if not member.can_borrow():
            return "Borrow limit reached"

        success, msg = book.check_out(member_id)
        if success:
            member.borrow_book(isbn)
        return msg

    def return_book(self, member_id, isbn):
        book = self.books.get(isbn)
        member = self.members.get(member_id)

        if not book or not member:
            return "Invalid Member or Book"

        book.return_book()
        member.return_book(isbn)
        return "Book returned successfully"

    def search_books(self, keyword):
        return [
            book for book in self.books.values()
            if keyword.lower() in book.title.lower()
            or keyword.lower() in book.author.lower()
            or keyword in book.isbn
        ]

    def save_data(self):
        os.makedirs("data", exist_ok=True)

        with open("data/books.json", "w") as f:
            json.dump({k: v.to_dict() for k, v in self.books.items()}, f, indent=4)

        with open("data/members.json", "w") as f:
            json.dump({k: v.to_dict() for k, v in self.members.items()}, f, indent=4)

    def load_data(self):
        try:
            with open("data/books.json") as f:
                data = json.load(f)
                self.books = {k: Book.from_dict(v) for k, v in data.items()}
        except FileNotFoundError:
            pass

        try:
            with open("data/members.json") as f:
                data = json.load(f)
                self.members = {k: Member.from_dict(v) for k, v in data.items()}
        except FileNotFoundError:
            pass

    def show_overdue_books(self):
        for book in self.books.values():
            if book.is_overdue():
                print(book)


# -------------------- MAIN MENU --------------------
def main():
    library = Library()

    while True:
        print("\n==============================")
        print("  LIBRARY MANAGEMENT SYSTEM")
        print("==============================")
        print("1. Add New Book")
        print("2. Register Member")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Search Books")
        print("6. View All Books")
        print("7. View Overdue Books")
        print("8. Save & Exit")
        print("0. Exit Without Saving")

        choice = input("Enter choice: ")

        if choice == "1":
            library.add_book(Book(
                input("Title: "),
                input("Author: "),
                input("ISBN: "),
                input("Year: ")
            ))
            print("Book added successfully")

        elif choice == "2":
            library.register_member(Member(
                input("Member Name: "),
                input("Member ID: ")
            ))
            print("Member registered")

        elif choice == "3":
            print(library.borrow_book(
                input("Member ID: "),
                input("Book ISBN: ")
            ))

        elif choice == "4":
            print(library.return_book(
                input("Member ID: "),
                input("Book ISBN: ")
            ))

        elif choice == "5":
            results = library.search_books(input("Search keyword: "))
            for book in results:
                print(book)

        elif choice == "6":
            for book in library.books.values():
                print(book)

        elif choice == "7":
            library.show_overdue_books()

        elif choice == "8":
            library.save_data()
            print("Data saved. Goodbye!")
            break

        elif choice == "0":
            print("Exited without saving.")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
