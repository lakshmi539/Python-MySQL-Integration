```python
class Employee:
    def __init__(self):
        self.Emp_Name = ""
        self.Emp_Id = 0
        self.Salary = 0

    def emp_data(self):
        print("***** ENTER EMPLOYEE DETAILS *****")
        self.Emp_Id = int(input("Enter Employee ID : "))
        self.Emp_Name = input("Enter Employee Name : ")
        self.Salary = float(input("Enter Salary : "))

    def display_emp(self):
        print("\n***** EMPLOYEE DETAILS *****")
        print("Employee ID :", self.Emp_Id)
        print("Employee Name :", self.Emp_Name)
        print("Salary :", self.Salary)


class Developer(Employee):
    def __init__(self):
        super().__init__()
        self.prg = ""
        self.exp = 0

    def developer_data(self):
        print("\n***** ENTER DEVELOPER DETAILS *****")
        self.prg = input("Enter Programming Language : ")
        self.exp = int(input("Enter Experience (Years) : "))

    def display_developer(self):
        print("\n***** DEVELOPER DETAILS *****")
        print("Programming Language :", self.prg)
        print("Experience :", self.exp)


class Manager(Employee):
    def __init__(self):
        super().__init__()
        self.dep_name = ""
        self.size = 0

    def manager_data(self):
        print("\n***** MANAGER DETAILS *****")
        self.dep_name = input("Department : ")
        self.size = int(input("Team Size : "))

    def display_manager(self):
        print("\n***** MANAGER DETAILS *****")
        print("Department :", self.dep_name)
        print("Team Size :", self.size)


d = Developer()
m = Manager()

print("========== DEVELOPER ==========")
d.emp_data()
d.developer_data()

d.display_emp()
d.display_developer()

print("\n========== MANAGER ==========")
m.emp_data()
m.manager_data()

m.display_emp()
m.display_manager()
```