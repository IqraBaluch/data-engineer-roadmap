class Point:

    def __init__(self,x):
        self.x = x

    def __eq__(self, other):
        #self.other = other
        return self.x == other.x



a = Point(2)
b = Point(2)
print(a == b)
print(Point(2) == Point(5))