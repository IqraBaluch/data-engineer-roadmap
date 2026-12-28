class Students:

    def __init__(self, marks):
        self.marks = marks

    def __lt__(self, other):
        return self.marks < other.marks

a = Students(7)
b = Students(9)
print(a < b)

students = [Students(70), Students(90), Students(50)]
result = sorted(students)
print([s.marks for s in result])