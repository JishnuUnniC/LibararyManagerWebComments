"""models/person.py

Abstract Person class demonstrating Abstraction in OOP.
Subclasses must implement display_role()
"""

from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name, user_id):
        self.name = name
        self.user_id = user_id

    @abstractmethod
    def display_role(self):
        pass
