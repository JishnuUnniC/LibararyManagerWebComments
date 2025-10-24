"""models/student.py

Student class inherits Person (demonstrates Inheritance)"""

from models.person import Person

class Student(Person):
    def display_role(self):
        print(f"{self.name} (ID: {self.user_id}) is a Student.")

    def request_book(self, book, library):
        """Student requests to borrow a book"""
        if library.issue_book(book):
            print(f"{self.name} issued '{book.get_title()}'.")
        else:
            print(f"'{book.get_title()}' not available.")
