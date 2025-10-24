"""models/librarian.py

Librarian class inherits Person (demonstrates Inheritance)
Responsible for adding books to Library"""

from models.person import Person

class Librarian(Person):
    def display_role(self):
        print(f"{self.name} (ID: {self.user_id}) is a Librarian.")

    def add_book(self, library, book):
        """Add a book to the library"""
        library.add_book(book)
        print(f"Librarian {self.name} added '{book.get_title()}'.")
