# @property
#
# What it does:
#   Lets a method be used like a plain value, with NO brackets.
#   r.area instead of r.area()
#
# Why use it:
#   area is worked out from w and h each time you ask.
#   So it is always correct, even if w or h change later.
#
# Rules:
#   1. Put @property directly above the def.
#   2. The method takes only self.
#   3. It must RETURN a value.
#   4. You read it without brackets.
#
# Compare:
#   normal method:   r.area()   (a call with brackets)
#   property:        r.area     (looks like a stored value)

class Rectangle:

    def __init__(self, w, h):
        self.w = w
        self.h = h

    @property
    def area(self):
        return self.w * self.h

r = Rectangle(2, 5)
print(r.area)