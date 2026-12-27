class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    @classmethod
    def from_text(cls, text):
        name, marks = text.split("-")
        return cls(name, int(marks))

s = Student.from_text("Ali-70")
print(s.name, s.marks)