"""models/book.py

OOP Book class demonstrating encapsulation and in-memory operations.
"""

class Book:
    def __init__(self, title, author, isbn):
        # Private attributes (__ prefix) demonstrate encapsulation
        self.__title = title
        self.__author = author
        self.__isbn = isbn
        self.__is_issued = False  # Book starts as available

    # Getter methods (read-only access)
    def get_title(self):
        return self.__title

    def get_author(self):
        return self.__author

    def get_isbn(self):
        return self.__isbn

    def is_issued(self):
        return self.__is_issued

    # State change methods for issue/return
    def issue(self):
        if not self.__is_issued:
            self.__is_issued = True
            return True
        return False

    def return_book(self):
        if self.__is_issued:
            self.__is_issued = False
            return True
        return False

    def __str__(self):
        status = 'Issued' if self.__is_issued else 'Available'
        return f"'{self.__title}' by {self.__author} | {status}"
