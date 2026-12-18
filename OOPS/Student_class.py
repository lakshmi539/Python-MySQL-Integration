class Student:
    def __init__(self, name, age):
        self.Name = name
        self.Age = age
    print("____Student Details____")
    def details(self):
        print("Name:",self.Name)
        print("Age:",self.Age)

s1 = Student("Anu", 22)
s1.details()

s2 = Student("Aarav", 22)
s2.details()

s3 = Student("Anuj", 22)
s3.details()