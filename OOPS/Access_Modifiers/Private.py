
class Student:
    def __init__(self):
        self.name = "Anu"
        self.__marks = 30

    def display(self):
        print("Student name:", self.name)
        print("Marks:", self.__marks)

s = Student()
s.display()
print(s.name)
print(s.__marks)