import json
import os
from library_system.book import Book
from library_system.member import Member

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
            return "Invalid details"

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
                self.books = {
                    k: Book.from_dict(v) for k, v in json.load(f).items()
                }
        except FileNotFoundError:
            pass

        try:
            with open("data/members.json") as f:
                self.members = {
                    k: Member.from_dict(v) for k, v in json.load(f).items()
                }
        except FileNotFoundError:
            pass
