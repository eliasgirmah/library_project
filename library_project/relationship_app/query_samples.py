import os
import django
import sys

# Add the project root directory to Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(project_root)

# Set the Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'library_project.settings')

# Setup Django
django.setup()

# Now import your models
from relationship_app.models import Author, Book, Library, Librarian

# 1. Create some sample data
def create_data():
    author1 = Author.objects.create(name="George Orwell")
    author2 = Author.objects.create(name="J.K. Rowling")

    book1 = Book.objects.create(title="1984", author=author1)
    book2 = Book.objects.create(title="Animal Farm", author=author1)
    book3 = Book.objects.create(title="Harry Potter", author=author2)

    library = Library.objects.create(name="Central Library")
    library.books.add(book1, book2, book3)

    Librarian.objects.create(name="Alice", library=library)

# 2. Query all books by a specific author
def query_books_by_author(author_name):
    author = Author.objects.get(name=author_name)
    books = Book.objects.filter(author=author)
    print(f"Books by {author.name}:")
    for book in books:
        print(f"- {book.title}")

# 3. List all books in a library
def list_books_in_library(library_name):
    library = Library.objects.get(name=library_name)
    print(f"Books in {library.name}:")
    for book in library.books.all():
        print(f"- {book.title} by {book.author.name}")

# 4. Retrieve the librarian for a library
def get_librarian_for_library(library_name):
    library = Library.objects.get(name=library_name)
    librarian = library.librarian
    print(f"Librarian for {library.name}: {librarian.name}")

if __name__ == "__main__":
    create_data()
    query_books_by_author("George Orwell")
    list_books_in_library("Central Library")
    get_librarian_for_library("Central Library")
