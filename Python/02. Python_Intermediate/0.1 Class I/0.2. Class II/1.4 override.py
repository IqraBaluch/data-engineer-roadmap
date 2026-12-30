# OVERRIDE
# A child can define a method with the SAME name as the parent's.
# Python finds the child's version first, so the child wins.

class Animal:

    def speak(self):
        return "..."

class Dog(Animal):

    def speak(self):            # same name as the parent's method
        return "Woof"

d = Dog()
print(d.speak())
# Output: (write it here after you run it)