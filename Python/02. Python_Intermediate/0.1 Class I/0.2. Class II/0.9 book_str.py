# __str__  (dunder = double underscore)
#
# What it does:
#   Decides what text print(obj) shows for an object.
#
# Without it:
#   print(b) shows something like <__main__.Book object at 0x...>
#   which tells a human nothing.
#
# With it:
#   Python calls b.__str__() whenever it needs the object as text,
#   for example in print(b) or str(b).
#
# Rules:
#   1. It takes only self.
#   2. It must RETURN a string. It does not print anything itself.
#   3. print(b) does the printing. __str__ only supplies the text.
#
# Same pattern as the other dunders:
#   len(x)   -> x.__len__()
#   a == b   -> a.__eq__(b)
#   a < b    -> a.__lt__(b)
#   x in y   -> y.__contains__(x)
#   print(x) -> x.__str__()


class Book:

    def __init__(self,book_name):
        self.book = book_name

    def __str__(self):
        return self.book

b = Book("Python")

print(b)
