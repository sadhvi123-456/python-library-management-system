from library_system.library import Library
from library_system.book import Book
from library_system.member import Member

def test_library_add():
    lib = Library()
    lib.add_book(Book("Test", "Author", "1"))
    assert "1" in lib.books
