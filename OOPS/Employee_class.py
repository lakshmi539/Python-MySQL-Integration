class Employee:
    def __init__(self):
        self.name = ""
        self.age = 0
        self.company = ""
        self.salary = 0
        self.location = ""
        self.email = ""
    def employee_data(self):
        self.name = input("Enter your name:")
        self.age = int(input("Enter your age:"))
        self.company =input("Enter your company:")
        self.salary = float(input("Enter your salary:"))
        self.location =input("Enter your location:")
        self.email =input("Enter your email:")
    def employee_info(self):
        print("_____Employee Details_____")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Company:", self.company)
        print("Salary:", self.salary)
        print("Location:", self.location)
        print("Email:", self.email)
e=Employee()
e.employee_data()
e.employee_info()
