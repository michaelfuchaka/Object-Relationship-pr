
class Book:
        def __init__ (self, title,  author, ISBN, publication_year):
            self.author = author
            self.title = title
            self.ISBN = ISBN
            self.publication_year = publication_year


class Library:
        def __init__(self, name, location):
            self.name = name
            self.location = location
            self.books = []


        def add_book(self, book):
            self.books.append(book)   
        
        def remove_book(self, book):
            if book in self.books:
                self.books.remove(book)
            else:
                print("Book not found in the library.")


        def find_book(self,title):
            for book in self.books:
                if book.title == title:
                    return book
            return None       
        
        def list_books(self):
            if not self.books:
                print("No books available in the library.")
            else:
                for book in self.books:
                    print(f"Title: {book.title}, Author: {book.author}, ISBN: {book.ISBN}, Year: {book.publication_year}")
    
        def count_books(self):
            return len(self.books)
        
        def find_books_by_author(self, author):
              found_books = []
              for book in self.books:
                   if book.author == author:
                        found_books.append(book)        
              return found_books



book1 = Book("The Great Gatsby", "F. Scott Fitzgerald", "978-0-7432-7356-5", 1925)
book2 = Book("To Kill a Mockingbird", "Harper Lee", "978-0-06-112008-4", 1960)
book3 = Book("1984", "George Orwell", "978-0-452-28423-4", 1949)
book4 = Book("Animal Farm", "George Orwell", "978-0-452-28424-1", 1945)

# Library
library = Library("City Central Library", "Downtown")


# Adding books to the library
library.add_book(book1)
library.add_book(book2)
library.add_book(book3)
library.add_book(book4)

# Test your methods
print(f"Total books: {library.count_books()}")
print("\nAll books in library:")
library.list_books()

# Find books by George Orwell (should find 2 books)
orwell_books = library.find_books_by_author("George Orwell")
print(f"\nBooks by George Orwell: {len(orwell_books)}")
for book in orwell_books:
    print(f"- {book.title}")

 # Remove one book and show new total
library.remove_book(book1)
print(f"\nAfter removing a book, total: {library.count_books()}")   