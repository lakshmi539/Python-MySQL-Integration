
class Student:
    def __init__(self):
        self.name="Anu"
        self._marks=20
class Result(Student):
    def display(self):
        print("Student name:",self.name)
        print("Mark:",self._marks)
r=Result()
r.display()
print(r.name)
print(r._marks)