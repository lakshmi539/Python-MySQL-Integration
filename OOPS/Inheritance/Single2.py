class Person:
    def __init__(self):
        self.name=""
        self.age=0
        self.place=""
        self.contact=""
    def person_info(self):
        self.name=input("Enter name:")
        self.age=int(input("Enter age:"))
        self.place=input("Enter place:")
        self.contact=input("Enter contact number:")
    def person_details(self):
        print("____Person Details____")
        print("Name:",self.name)
        print("Age:",self.age)
        print("Place:",self.place)
        print("Contact:",self.contact)
class Student(Person):
    def __init__(self):
        self.course=""
        self.mark=0
        self.email=""
    def student_info(self):
        self.course=input("Enter course name:")
        self.college=input("Enter college:")
        self.email=input("Enter email:")
        self.university=input("Enter university:")
    def student_details(self):
        print("____Student Details____")
        print("Course:",self.course)
        print("College:",self.college)
        print("Email:",self.email)
        print("University:",self.university)

p=Person()
s=Student()
p.person_info()
p.person_details()
s.student_info()
s.student_details()

