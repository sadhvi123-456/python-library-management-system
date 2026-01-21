from library_system.book import Book

def test_book_borrow():
    book = Book("Python", "Author", "123")
    success, _ = book.check_out("M1")
    assert success
