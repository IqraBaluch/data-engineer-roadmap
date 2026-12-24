class Book:

    def __init__(self, title):
        self.title = title


class Library:

    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def __len__(self):
        return len(self.books)


b1 = Book("Python")
b2 = Book("SQL")

library = Library()
library.add_book(b1)
library.add_book(b2)

print(len(library))