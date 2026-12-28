# @classmethod
#
# What it does:
#   A method that receives the CLASS (cls), not an object (self).
#   Used as a second way to create objects.
#
# Why use it:
#   __init__ needs name and marks as separate values.
#   from_text lets us create a Student from one piece of text: "Ali-70".
#
# Rules:
#   1. Put @classmethod directly above the def.
#   2. The first parameter is cls (the class itself).
#   3. cls(...) works exactly like Student(...).
#   4. Call it on the class: Student.from_text("...")

class Student:

    def __init__(self, name, marks):
        self.name = name          # save the name on this object
        self.marks = marks        # save the marks on this object

    @classmethod
    def from_text(cls, text):
        name, marks = text.split("-")   # "Ali-70" -> ["Ali", "70"] -> two variables
        return cls(name, int(marks))    # int() turns "70" (text) into 70 (number)
                                        # cls(...) creates a new Student object

s = Student.from_text("Ali-70")   # no object yet, so we call it on the class
print(s.name, s.marks)
# Output: (write it here after you run it)