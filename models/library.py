"""models/library.py

Library class demonstrating composition (has multiple Book objects).
"""

class Library:
    def __init__(self, name):
        self.name = name
        self.books = []  # Holds Book objects

    def add_book(self, book):
        """Add a Book object to library"""
        self.books.append(book)

    def display_books(self):
        """Print all books in library"""
        for book in self.books:
            print(book)

    def issue_book(self, book):
        """Issue a book if available"""
        if book in self.books and not book.is_issued():
            book.issue()
            return True
        return False

    def return_book(self, book):
        """Return a previously issued book"""
        if book in self.books and book.is_issued():
            book.return_book()
            return True
        return False
