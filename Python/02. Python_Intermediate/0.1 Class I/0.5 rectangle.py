class Rectangle:

    def __init__(self, width, height):
        self.width = width  
        self.height = height


    def area(self):
        return self.width*self.height

    def perimeter(self):
        return 2*(self.width+self.height)

rect_obj = Rectangle(3,4)

print(rect_obj.area())
print(rect_obj.perimeter())
