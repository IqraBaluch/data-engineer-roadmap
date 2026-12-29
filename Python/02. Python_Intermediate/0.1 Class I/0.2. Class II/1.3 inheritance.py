# INHERITANCE
#
# What it does:
#   A child class gets all the methods and data of a parent class
#   without rewriting them.
#
# Words:
#   parent class (base class)  = the one we borrow from   -> Animal
#   child class  (subclass)    = the one that borrows      -> Dog
#
# How to write it:
#   class Child(Parent):
#   The parent's name goes in brackets after the child's name.
#
# Rule:
#   Python looks for a method in the child first.
#   If the child doesn't have it, Python looks in the parent.
#
# Why use it:
#   Write shared behaviour once, in the parent.
#   Every child gets it for free.

class Animal:

    def speak(self):            # defined once, in the parent
        return "..."

class Dog(Animal):              # Dog inherits from Animal
    pass                        # nothing of its own for now

d = Dog()                       # make one Dog object
print(d.speak())                # Dog has no speak, so Python uses Animal's
# Output: (write it here after you run it)