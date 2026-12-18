class Teacher:
    def __init__(self):
        self.id = id
        self.name = ""
        self.age = 0
        self.place = ""
        self.college = ""
        self.qualification = ''
        self.salary = 0
        self.contact_no = ''
        self.email = ""
    def teacher_info(self):
        self.id=int(input("Enter your ID:"))
        self.name = input("Enter your name:")
        self.age = int(input("Enter your age:"))
        self.place = input("Enter your place:")
        self.salary = float(input("Enter your salary:"))
        self.college = input("Enter your college:")
        self.email = input("Enter your email:")
        self.qualification = input("Enter your qualification:")
        self.contact_no=input("Enter you contact number:")
    def teacher_details(self):
        print("____Details____")
        print("ID:", self.id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Place:", self.place)
        print("College:", self.college)
        print("Salary:", self.salary)
        print("Contact Number:", self.contact_no)
        print("Email:", self.email)
        print("Qualification:", self.qualification)

t=Teacher()
t.teacher_info()
t.teacher_details()


