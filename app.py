"""app.py

Basic Flask Web App for Library Management System with Extensive Comments.
Plain HTML/CSS version. No authentication.
OOP backend integrated with SQLite via SQLAlchemy.

Features:
- View all books
- Add a new book
- Borrow a book
- Return a book

The in-memory OOP classes (Book, Library) demonstrate OOP concepts like:
Encapsulation, Composition, Inheritance (for student/librarian)
"""

import os
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

# Import OOP classes (used for teaching/demo)
from models.book import Book
from models.library import Library

# Determine project base directory
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_DIR = os.path.join(BASE_DIR, 'database')
os.makedirs(DB_DIR, exist_ok=True)

# Initialize Flask app
app = Flask(__name__)

# Secret key required for Flask flash messages
app.secret_key = 'change_this_secret_in_production'

# SQLite database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(DB_DIR, 'library.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize SQLAlchemy ORM for DB interaction
db = SQLAlchemy(app)

# --------------------
# Database model
# --------------------
class BookModel(db.Model):
    """Database representation of a book"""
    id = db.Column(db.Integer, primary_key=True)   # Unique ID
    title = db.Column(db.String(200), nullable=False)  # Book title
    author = db.Column(db.String(200), nullable=False) # Author name
    available = db.Column(db.Boolean, default=True)     # Availability flag

    def __repr__(self):
        return f"<Book {self.title}>"

# Create tables if they don't exist
with app.app_context():
    db.create_all()

# In-memory Library object for demonstrating OOP concepts
oop_library = Library('Central Library')

# --------------------
# Routes
# --------------------
@app.route('/')
def index():
    """Home page with welcome message"""
    return render_template('index.html')

@app.route('/books')
def books():
    """Display all books in the database"""
    all_books = BookModel.query.order_by(BookModel.id).all()  # Retrieve all books
    return render_template('books.html', books=all_books)

@app.route('/add_book', methods=['GET','POST'])
def add_book():
    """Add a new book to the library"""
    if request.method == 'POST':
        title = request.form.get('title','').strip()  # Get book title
        author = request.form.get('author','').strip() # Get author name

        if not title or not author:
            flash('Title and author are required.')
            return redirect(url_for('add_book'))

        # Add book to database
        new_book = BookModel(title=title, author=author)
        db.session.add(new_book)
        db.session.commit()

        # Demonstrate OOP: create in-memory Book and add to Library
        book_obj = Book(title, author, isbn='N/A')
        oop_library.add_book(book_obj)

        flash('Book added successfully.')
        return redirect(url_for('books'))

    return render_template('add_book.html')

@app.route('/borrow/<int:book_id>')
def borrow(book_id):
    """Mark a book as borrowed"""
    book = BookModel.query.get(book_id)
    if not book:
        flash('Book not found.')
        return redirect(url_for('books'))

    if not book.available:
        flash('Book already borrowed.')
        return redirect(url_for('books'))

    book.available = False  # Change availability in DB
    db.session.commit()
    flash(f"You borrowed '{book.title}'.")
    return redirect(url_for('books'))

@app.route('/return/<int:book_id>')
def return_book(book_id):
    """Return a previously borrowed book"""
    book = BookModel.query.get(book_id)
    if not book:
        flash('Book not found.')
        return redirect(url_for('books'))

    if book.available:
        flash('Book is already available.')
        return redirect(url_for('books'))

    book.available = True  # Mark book as available in DB
    db.session.commit()
    flash(f"'{book.title}' returned successfully.")
    return redirect(url_for('books'))

if __name__ == '__main__':
    # Optional: Add sample books if database is empty
    with app.app_context():
        if BookModel.query.count() == 0:
            db.session.add_all([
                BookModel(title='Python 101', author='Guido van Rossum'),
                BookModel(title='Clean Code', author='Robert C. Martin'),
                BookModel(title='Data Science Handbook', author='Jake VanderPlas'),
            ])
            db.session.commit()
    app.run(debug=True)
